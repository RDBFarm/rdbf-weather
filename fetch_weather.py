#!/usr/bin/env python3
"""
Red Devil Bison Farm — Weather Pre-Processor
Fetches all five weather sources and writes weather_summary.json.

Sources (per RDBF spec, Session 1, April 2026):
  1. Weather Underground PWS KMDPOOLE58  — current conditions, actual rain accumulation
  2. Open-Meteo                          — soil temps (0cm/6cm), precip history+forecast, weathercode
  3. NWS Alerts                          — active alerts for the farm's coordinates
  4. currentuvindex.com                  — hourly UV forecast (UTC -> America/New_York conversion)
  5. US Drought Monitor                  — county drought status, FIPS 24031 (Thursdays only)

Data-integrity rules (non-negotiable):
  - No value is ever estimated or invented. Missing data = null + a note in "errors".
  - All times converted to America/New_York before being written.
  - UV crossing times sanity-checked against sunrise/sunset. Failures -> null + flag.
  - Rain (WMO 51-67): accumulation from Weather Underground (actual).
    Snow (71-77) / freezing rain (56-57): Open-Meteo values, labeled as estimates.
    Fog (45-48): NOT precipitation.
"""

import base64
import csv
import gzip
import io
import json
import math
import os
import sys
import time
import urllib.parse
import urllib.request
import urllib.error
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

# ── Constants ────────────────────────────────────────────────────────────────
LAT, LON = 39.151, -77.462
STATION_ID = "KMDPOOLE58"
FIPS = "24031"  # Montgomery County, MD
TZ = ZoneInfo("America/New_York")
OUTPUT_FILE = "weather_summary.json"
HISTORY_FILE = "weather_history.csv"
USER_AGENT = "RDBF-preprocessor (github.com/rdbfarm)"

WU_API_KEY = os.environ.get("WU_API_KEY", "").strip()

errors = []  # human-readable list of anything that failed


def fetch_json(url, headers=None, timeout=30):
    """GET a URL, return parsed JSON or None (never raises)."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        errors.append(f"{url.split('?')[0]} -> {type(e).__name__}: {e}")
        return None


def fetch_text(url, headers=None, timeout=30):
    """GET a URL, return raw text or None (never raises). For CSV endpoints."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8")
    except Exception as e:
        errors.append(f"{url.split('?')[0]} -> {type(e).__name__}: {e}")
        return None


def fetch_bytes(url, timeout=60):
    """GET a URL, return raw bytes or None (never raises). For images."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except Exception as e:
        errors.append(f"{url.split('?')[0]} -> {type(e).__name__}: {e}")
        return None


def load_previous():
    """Load the previous weather_summary.json if present (to carry forward drought data)."""
    try:
        with open(OUTPUT_FILE) as f:
            return json.load(f)
    except Exception:
        return None


# Dew point says what relative humidity cannot: how much water is actually in
# the air. 60% humidity means something different at 55F and at 90F, which is
# why "humid" cannot be read off the percentage alone. The bands below are the
# conventional comfort scale, not this farm's invention — they ship with the
# number so nobody has to remember which way they run, and so a reader can tell
# a published convention from somebody's opinion.
DEW_POINT_BANDS = [
    (50, "dry"), (55, "very comfortable"), (60, "comfortable"),
    (65, "noticeably humid"), (70, "humid"), (75, "oppressive"),
]
DEW_POINT_SCALE = {
    "units": "F",
    "source": "conventional dew-point comfort scale",
    "bands": ["<50 dry", "50-54 very comfortable", "55-59 comfortable",
              "60-64 noticeably humid", "65-69 humid", "70-74 oppressive",
              ">=75 extreme"],
    "note": "Dew point, not relative humidity. 60% humidity is dry at 55F and "
            "sodden at 90F; the percentage alone cannot say which.",
}


def dew_point_band(f):
    """Plain-language band for a dew point in Fahrenheit, or None."""
    if f is None:
        return None
    for edge, label in DEW_POINT_BANDS:
        if f < edge:
            return label
    return "extreme"


def dew_point_from(temp_f, rh_pct):
    """Dew point from temperature and relative humidity, Magnus formula.

    Only a fallback. The station reports dew point directly and that reading is
    preferred — this exists so a missing field does not take the whole figure
    with it.
    """
    if temp_f is None or rh_pct is None or rh_pct <= 0:
        return None
    try:
        tc = (float(temp_f) - 32) * 5 / 9
        a, b = 17.625, 243.04
        g = math.log(float(rh_pct) / 100) + (a * tc) / (b + tc)
        dc = (b * g) / (a - g)
        return round(dc * 9 / 5 + 32, 1)
    except (ValueError, ZeroDivisionError):
        return None


# ── 1. Weather Underground (current conditions + actual rain) ───────────────
def get_wu():
    out = {
        "source": STATION_ID,
        "temp_f": None, "humidity_pct": None,
        "dew_point_f": None, "dew_point_band": None, "dew_point_source": None,
        "wind_mph": None, "wind_dir_deg": None,
        "precip_today_in": None, "precip_rate_in_hr": None,
        "obs_time_local": None,
    }
    if not WU_API_KEY:
        errors.append("WU_API_KEY secret not set — Weather Underground skipped")
        return out
    url = (f"https://api.weather.com/v2/pws/observations/current"
           f"?stationId={STATION_ID}&format=json&units=e&apiKey={WU_API_KEY}")
    data = fetch_json(url)
    if not data:
        return out
    try:
        obs = data["observations"][0]
        imp = obs.get("imperial", {})
        out.update({
            "temp_f": imp.get("temp"),
            "humidity_pct": obs.get("humidity"),
            "wind_mph": imp.get("windSpeed"),
            "wind_dir_deg": obs.get("winddir"),
            "precip_today_in": imp.get("precipTotal"),
            "precip_rate_in_hr": imp.get("precipRate"),
            "obs_time_local": obs.get("obsTimeLocal"),
        })
        dp = imp.get("dewpt")
        out["dew_point_source"] = "station"
        if dp is None:
            dp = dew_point_from(out["temp_f"], out["humidity_pct"])
            out["dew_point_source"] = "derived from station temp and humidity"
        out["dew_point_f"] = dp
        out["dew_point_band"] = dew_point_band(dp)
        out["dew_point_scale"] = DEW_POINT_SCALE
    except (KeyError, IndexError, TypeError) as e:
        errors.append(f"Weather Underground parse error: {e}")
    return out


def get_wu_7day_summary():
    """Full daily summaries for the past 7 days from the station (actuals).
    Returns the raw 'summaries' list so callers can pull precip history AND
    build the 'yesterday' report from a single API call."""
    if not WU_API_KEY:
        return None
    url = (f"https://api.weather.com/v2/pws/dailysummary/7day"
           f"?stationId={STATION_ID}&format=json&units=e&apiKey={WU_API_KEY}")
    data = fetch_json(url)
    if not data:
        return None
    return data.get("summaries") or None


def wu_7day_precip(summaries):
    """Extract just date + precip from the summaries list (past 7 days)."""
    if not summaries:
        return None
    days = []
    try:
        for s in summaries:
            days.append({
                "date": (s.get("obsTimeLocal") or "")[:10] or None,
                "precip_in": s.get("imperial", {}).get("precipTotal"),
            })
    except (TypeError, AttributeError) as e:
        errors.append(f"Weather Underground 7-day parse error: {e}")
        return None
    return days or None


def wu_yesterday(summaries, now_local):
    """Build yesterday's daily summary from the station's own records.
    Matches the summary row whose local date == yesterday. All actuals; any
    field the station didn't report stays null (never estimated)."""
    out = {"source": STATION_ID, "date": None,
           "temp_high_f": None, "temp_low_f": None, "temp_avg_f": None,
           "humidity_high_pct": None, "humidity_low_pct": None, "humidity_avg_pct": None,
           "wind_avg_mph": None, "wind_high_mph": None, "wind_gust_high_mph": None,
           "wind_dir_avg_deg": None, "precip_total_in": None,
           "narrative": None}
    if not summaries:
        errors.append("Yesterday report: no station summaries available")
        return out

    yday = (now_local.date() - timedelta(days=1)).isoformat()
    match = None
    for s in summaries:
        if (s.get("obsTimeLocal") or "")[:10] == yday:
            match = s
            break
    if match is None:
        errors.append(f"Yesterday report: no station record for {yday}")
        return out

    imp = match.get("imperial", {})
    out["date"] = yday
    out["temp_high_f"] = imp.get("tempHigh")
    out["temp_low_f"] = imp.get("tempLow")
    out["temp_avg_f"] = imp.get("tempAvg")
    out["humidity_high_pct"] = match.get("humidityHigh")
    out["humidity_low_pct"] = match.get("humidityLow")
    out["humidity_avg_pct"] = match.get("humidityAvg")
    out["wind_dir_avg_deg"] = match.get("winddirAvg")
    out["wind_avg_mph"] = imp.get("windspeedAvg")
    out["wind_high_mph"] = imp.get("windspeedHigh")
    out["wind_gust_high_mph"] = imp.get("windgustHigh")
    out["precip_total_in"] = imp.get("precipTotal")

    # Plain-language narrative for the voice debrief. Only mentions values that
    # are present; skips any the station didn't report rather than inventing them.
    hi, lo = out["temp_high_f"], out["temp_low_f"]
    rain = out["precip_total_in"]
    gust = out["wind_gust_high_mph"]
    parts = []
    if hi is not None and lo is not None:
        parts.append(f"High {hi:.0f}, low {lo:.0f}")
    elif hi is not None:
        parts.append(f"High {hi:.0f}")
    if rain is not None:
        parts.append("no rain" if rain == 0 else f"{rain:.2f} inches of rain")
    if gust is not None and gust >= 20:
        parts.append(f"gusts to {gust:.0f} mph")
    out["narrative"] = ("Yesterday at the farm: " + ", ".join(parts) + "."
                        if parts else None)
    return out


# ── 2. Open-Meteo (soil temps, precip history + forecast, weathercode) ──────
# Where this run's Open-Meteo answer came from, for data_integrity.
OM_VIA = {"via": None, "fetched_at": None}

# How old an answer the Worker passed on may be and still be used. The soil
# reading is the latest hour at or before the run's own time; an answer
# fetched long before the run began would hand it a forecast hour instead.
OM_HANDOFF_MAX_AGE = timedelta(minutes=30)


def om_from_worker(url, now_local):
    """The Open-Meteo answer rdbf-app's Worker fetched just before starting
    this run, if it passed one on (OM_PAYLOAD: gzip, then base64), else None.

    Open-Meteo limits its free API per address, "and application", and its
    terms say: "Consider using Cloudflare Workers, as we apply limits per
    Cloudflare user." GitHub's runners share their addresses; from 2026-11-12
    one try from here failed in 5 runs of 10. So the Worker asks, from the
    farm's own Cloudflare account, and hands the answer over. Anything wrong
    with it is said, and the run asks Open-Meteo itself as before."""
    b64 = os.environ.get("OM_PAYLOAD", "").strip()
    if not b64:
        return None
    try:
        data = json.loads(gzip.decompress(base64.b64decode(b64)).decode("utf-8"))
        at = datetime.fromisoformat(os.environ.get("OM_AT", "").replace("Z", "+00:00"))
    except Exception as e:
        errors.append(f"the Worker's Open-Meteo answer could not be read ({type(e).__name__}); "
                      "asked Open-Meteo directly")
        return None
    age = now_local - at
    if age > OM_HANDOFF_MAX_AGE or age < -timedelta(minutes=5):
        errors.append(f"the Worker's Open-Meteo answer was fetched {at.astimezone(TZ):%-I:%M %p %Z}, "
                      "too far from this run; asked Open-Meteo directly")
        return None
    # It must answer the question this script asks: every field the URL names.
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    missing = [f"{part}.{k}" for part in ("hourly", "daily")
               for k in q.get(part, [""])[0].split(",")
               if k and k not in (data.get(part) or {})]
    if missing:
        errors.append("the Worker's Open-Meteo answer lacks " + ", ".join(missing[:4])
                      + "; asked Open-Meteo directly")
        return None
    OM_VIA.update(via="rdbf-app Worker (Cloudflare)",
                  fetched_at=at.astimezone(TZ).isoformat(timespec="seconds"))
    return data


def get_open_meteo(now_local=None):
    # Confirmed-working URL from the April session, plus sunrise/sunset for UV sanity checks.
    url = ("https://api.open-meteo.com/v1/forecast"
           f"?latitude={LAT}&longitude={LON}"
           "&hourly=soil_temperature_0cm,soil_temperature_6cm,snowfall,snow_depth,weathercode,rain,"
           "windspeed_10m,winddirection_10m,windgusts_10m,uv_index,temperature_2m,dewpoint_2m"
           "&daily=weathercode,snowfall_sum,rain_sum,precipitation_sum,uv_index_max,"
           "precipitation_probability_max,sunrise,sunset,"
           "temperature_2m_max,temperature_2m_min,"
           "windspeed_10m_max,windgusts_10m_max,winddirection_10m_dominant"
           "&temperature_unit=fahrenheit&windspeed_unit=mph"
           "&timezone=America%2FNew_York&past_days=7")
    handed = om_from_worker(url, now_local or datetime.now(TZ))
    if handed is not None:
        return handed
    # Three tries, 20 s apart, as backtest_open_meteo.py does. One try was
    # all this had, and from 2026-11-12 one try failed in 5 runs of 10 (TLS
    # handshake timeouts, once a 429), each time losing the soil temperatures,
    # the forecast and UV for the whole run. A failed try stays in the errors,
    # so a run that needed a retry still says so.
    for attempt in range(3):
        if attempt:
            time.sleep(20)
        data = fetch_json(url)
        if data is not None:
            if attempt:
                errors.append(f"Open-Meteo answered on try {attempt + 1} of 3")
            OM_VIA.update(via="this run (GitHub)",
                          fetched_at=datetime.now(TZ).isoformat(timespec="seconds"))
            return data
    return None


def latest_non_null(times, values, now_local):
    """Most recent hourly value at or before now (never a future/forecast value)."""
    best = None
    for t, v in zip(times or [], values or []):
        if v is None:
            continue
        ts = datetime.fromisoformat(t).replace(tzinfo=TZ)
        if ts <= now_local:
            best = (ts, v)
    return best


def classify_precip(code):
    """WMO weathercode -> precip type per RDBF rules."""
    if code is None:
        return "unknown"
    if 45 <= code <= 48:
        return "fog_not_precip"
    if code in (56, 57):
        return "freezing_rain"
    if (51 <= code <= 55) or (60 <= code <= 67):
        return "rain"
    if 71 <= code <= 77 or code in (85, 86):
        return "snow"
    if code in (80, 81, 82):
        return "rain"
    if code in (95, 96, 99):
        return "thunderstorm"
    return "none"


# ── Wind direction helpers ───────────────────────────────────────────────────
# Directions are the meteorological convention: the direction the wind blows
# FROM. So 225 degrees = wind out of the southwest ("southwesterly").
_COMPASS_16 = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
               "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
_COMPASS_8_WORD = ["north", "northeast", "east", "southeast",
                   "south", "southwest", "west", "northwest"]


def deg_to_compass(deg):
    """Degrees -> 16-point compass abbreviation (e.g. 200 -> 'SSW'). None-safe."""
    if deg is None:
        return None
    return _COMPASS_16[int((deg % 360) / 22.5 + 0.5) % 16]


def deg_to_word(deg):
    """Degrees -> spoken 8-point word (e.g. 225 -> 'southwest'). None-safe."""
    if deg is None:
        return None
    return _COMPASS_8_WORD[int((deg % 360) / 45 + 0.5) % 8]


def circular_mean_dir(pairs):
    """Speed-weighted average wind direction for a set of (degrees, speed) pairs.

    Directions are circular, so a plain numeric average is wrong (350 and 10
    should average to 0, not 180). We convert each direction to a unit vector,
    weight it by that hour's wind speed (so calm hours barely count), sum, and
    take the resulting angle. Returns degrees (0-360) or None if no usable data."""
    x = y = tot = 0.0
    has_speed = any(s for _, s in pairs if s)
    for deg, spd in pairs:
        if deg is None:
            continue
        w = (spd if (spd and spd > 0) else 0.0) if has_speed else 1.0
        if w <= 0:
            continue
        r = math.radians(deg)
        x += w * math.cos(r)
        y += w * math.sin(r)
        tot += w
    if tot == 0:
        return None
    return math.degrees(math.atan2(y, x)) % 360


def _wind_narrative(blocks):
    """Plain-language, factual wind sentence from the per-period blocks.
    States direction and speed only — no advice. Notes when the wind shifts."""
    if not blocks:
        return None
    when = {"morning": "this morning", "afternoon": "in the afternoon",
            "evening": "in the evening"}
    parts = []
    prev_word = None
    for idx, b in enumerate(blocks):
        word = b.get("from_word") or "variable"
        spd = b.get("avg_speed_mph")
        gust = b.get("max_gust_mph")
        spd_txt = f" around {spd:.0f} mph" if spd is not None else ""
        gust_txt = f" (gusting to {gust:.0f})" if (gust is not None and gust >= 20) else ""
        w = when[b["period"]]
        if idx == 0:
            parts.append(f"Winds from the {word}{spd_txt} {w}{gust_txt}")
        elif word != prev_word:
            parts.append(f"shifting to the {word}{spd_txt} {w}{gust_txt}")
        else:
            parts.append(f"staying out of the {word}{spd_txt} {w}{gust_txt}")
        prev_word = word
    return ", ".join(parts) + "."


def build_wind_today(hourly, now_local):
    """Today's wind by period (morning / afternoon / evening) with a spoken
    narrative. Uses Open-Meteo hourly wind. Any period with no data is skipped;
    if there is no wind data at all, the block is empty and a note is logged."""
    out = {"source": "Open-Meteo", "date": None, "periods": [], "narrative": None}
    if not hourly:
        return out
    times = hourly.get("time") or []
    dirs = hourly.get("winddirection_10m") or []
    spds = hourly.get("windspeed_10m") or []
    gusts = hourly.get("windgusts_10m") or []
    today = now_local.date().isoformat()
    out["date"] = today

    rows = []  # (hour, dir_deg, speed, gust) for today only
    for i, t in enumerate(times):
        if not t.startswith(today):
            continue
        try:
            hr = datetime.fromisoformat(t).hour
        except (ValueError, TypeError):
            continue
        rows.append((hr,
                     dirs[i] if i < len(dirs) else None,
                     spds[i] if i < len(spds) else None,
                     gusts[i] if i < len(gusts) else None))
    if not rows:
        errors.append("Wind narrative: no hourly wind data for today")
        return out

    # [start_hour, end_hour) in local time
    period_defs = [("morning", 6, 12), ("afternoon", 12, 18), ("evening", 18, 23)]
    for label, h0, h1 in period_defs:
        pr = [(d, s, g) for (hr, d, s, g) in rows if h0 <= hr < h1]
        pairs = [(d, s) for (d, s, g) in pr if d is not None]
        if not pairs:
            continue
        mean_deg = circular_mean_dir(pairs)
        speeds = [s for (d, s, g) in pr if s is not None]
        period_gusts = [g for (d, s, g) in pr if g is not None]
        out["periods"].append({
            "period": label,
            "from_deg": round(mean_deg) if mean_deg is not None else None,
            "from_compass": deg_to_compass(mean_deg),
            "from_word": deg_to_word(mean_deg),
            "avg_speed_mph": round(sum(speeds) / len(speeds), 1) if speeds else None,
            "max_gust_mph": max(period_gusts) if period_gusts else None,
        })

    out["narrative"] = _wind_narrative(out["periods"])
    return out


# ── 3. NWS forecast wording ──────────────────────────────────────────────────
def get_nws_forecast():
    """The forecaster's own sentences for the current period and the next.

    Everything else in this file is numbers, and every sentence built from them
    is one we wrote. This is the National Weather Service describing the day in
    its own words - a synopsis from the people whose job it is, rather than
    prose assembled out of a temperature and a wind speed.

    Two hops: the point lookup returns the gridpoint URL, which returns the
    periods. Either can fail, and then this stays null rather than falling back
    to something invented.
    """
    out = {"source": "api.weather.gov", "period": None, "short": None,
           "detailed": None, "temp_f": None, "is_daytime": None, "next": None,
           "days": {}}
    headers = {"Accept": "application/geo+json"}
    point = fetch_json(f"https://api.weather.gov/points/{LAT},{LON}", headers=headers)
    url = ((point or {}).get("properties") or {}).get("forecast")
    if not url:
        return out
    data = fetch_json(url, headers=headers)
    periods = ((data or {}).get("properties") or {}).get("periods") or []
    if not periods:
        return out
    out["days"] = nws_daily_temps(periods)
    now, nxt = periods[0], (periods[1] if len(periods) > 1 else None)
    out.update(period=now.get("name"), short=now.get("shortForecast"),
               detailed=now.get("detailedForecast"), temp_f=now.get("temperature"),
               is_daytime=now.get("isDaytime"))
    if nxt:
        out["next"] = {"period": nxt.get("name"), "short": nxt.get("shortForecast"),
                       "detailed": nxt.get("detailedForecast"),
                       "temp_f": nxt.get("temperature")}
    return out


def nws_daily_temps(periods):
    """{date: {"high", "low"}} from the NWS's 12-hour periods.

    A day's high is its daytime period; its low is the night period that ends
    that morning, so a night that starts after noon belongs to the next day.
    This is exactly how forecast_log.py's parse_nws scores the NWS, so the
    3-day outlook shows what forecast_bias_review_2026-12-23.md measured.
    """
    days = {}
    for p in periods:
        try:
            start = datetime.fromisoformat(p["startTime"]).astimezone(TZ)
        except Exception:
            continue
        t = p.get("temperature")
        if not isinstance(t, (int, float)) or isinstance(t, bool):
            continue
        if str(p.get("temperatureUnit", "F")).upper() == "C":
            t = t * 9 / 5 + 32
        if p.get("isDaytime"):
            days.setdefault(start.date().isoformat(), {"high": None, "low": None})["high"] = t
        else:
            d = start.date() if start.hour < 12 else start.date() + timedelta(days=1)
            days.setdefault(d.isoformat(), {"high": None, "low": None})["low"] = t
    return days


# ── 3. NWS Alerts ────────────────────────────────────────────────────────────
def get_nws_alerts():
    out = {"source": "api.weather.gov", "active_count": 0, "alerts": [],
           "frost_or_freeze_active": False, "test_messages_filtered": 0}
    data = fetch_json(f"https://api.weather.gov/alerts/active?point={LAT},{LON}",
                      headers={"Accept": "application/geo+json"})
    if data is None:
        out["active_count"] = None
        return out
    for feat in data.get("features", []):
        p = feat.get("properties", {})
        event = p.get("event")

        # NWS periodically pushes non-weather "Test Message" entries to verify
        # the feed. Exclude them from the real alert count, but record that one
        # was seen so it's accounted for, not silently dropped.
        status = (p.get("status") or "").lower()
        is_test = (status == "test") or (event and "test message" in event.lower())
        if is_test:
            out["test_messages_filtered"] += 1
            continue

        out["alerts"].append({
            "event": event,
            "severity": p.get("severity"),
            "headline": p.get("headline"),
            "onset": p.get("onset"),
            "ends": p.get("ends"),
        })
        if event and any(w in event.lower() for w in ("frost", "freeze")):
            out["frost_or_freeze_active"] = True
    out["active_count"] = len(out["alerts"])
    return out


# ── 4. UV Index (UTC -> ET conversion + sanity check) ────────────────────────
def _uv_peak_time(points):
    """The time of the day's UV peak, interpolated between hourly readings.

    The raw series can only name an hour: "the largest reading was 2 PM". But
    UV through midday is a smooth curve, and the true maximum almost never falls
    exactly on the hour — reporting 2:00 PM implies a precision the data does
    not have and is wrong by up to half an hour either way.

    A parabola through the peak hour and its two neighbours has its vertex where
    the curve turns. That is the standard reading of three samples around a
    maximum and is the same move as interpolating the crossings, applied to a
    turning point instead of a threshold.

    Returns (time, index). Falls back to the sampled hour when the peak sits at
    the end of the series or the three points are collinear, because a vertex
    cannot be located from those.
    """
    if not points:
        return None, None
    i = max(range(len(points)), key=lambda k: points[k][1])
    if i == 0 or i == len(points) - 1:
        return points[i][0], i
    y0, y1, y2 = points[i - 1][1], points[i][1], points[i + 1][1]
    denom = y0 - 2 * y1 + y2
    if denom == 0:
        return points[i][0], i
    offset = 0.5 * (y0 - y2) / denom          # in units of one sample interval
    offset = max(-1.0, min(1.0, offset))      # never leave the bracketing hours
    step = points[i + 1][0] - points[i][0]
    return points[i][0] + step * offset, i


def _uv3_crossings(points, threshold=3.0):
    """Times UV rises through and falls back below `threshold`, interpolated.

    Readings are hourly, so the raw series only says "UV was >= 3 at 4 PM and
    2.9 at 5 PM" — reporting 4 PM as the falling crossing is up to an hour
    early, in the direction that under-warns. Straight-line interpolation
    between the two bracketing readings puts the crossing within a few minutes.
    Returns (rise, fall) as datetimes; either may be a series endpoint if UV
    was already past the threshold when the day's readings begin or end.
    """
    def at(p0, p1):
        (t0, u0), (t1, u1) = p0, p1
        if u1 == u0:
            return t0
        return t0 + (t1 - t0) * ((threshold - u0) / (u1 - u0))

    rise = fall = None
    for i in range(len(points) - 1):
        u0, u1 = points[i][1], points[i + 1][1]
        if u0 < threshold <= u1 and rise is None:
            rise = at(points[i], points[i + 1])
        if u0 >= threshold > u1:
            fall = at(points[i], points[i + 1])

    above = [t for t, u in points if u >= threshold]
    if rise is None:                 # already above at the first reading
        rise = min(above)
    if fall is None:                 # still above at the last reading
        fall = max(above)
    return rise, fall


def get_uv(sunrise_iso, sunset_iso, om):
    """Daily UV peak and the times UV crosses 3, plus the current reading.

    The peak and crossings come from Open-Meteo's hourly uv_index, which covers
    the WHOLE calendar day (the request carries past_days, so morning hours are
    present even on an evening run). currentuvindex.com is a forecast: its array
    starts at the current hour, so on the 5:35 PM run the real ~1 PM peak has
    already fallen out of it and the max of what remains is a couple of evening
    hours near zero. Reading the peak from there understated every archived day.
    It is still the better source for "right now", so that is all it is used for.
    """
    out = {"source": "open-meteo (daily peak + crossings), currentuvindex.com (current)",
           "timezone": "America/New_York",
           "current_uvi": None, "above_3_time_et": None, "below_3_time_et": None,
           "peak_uvi": None, "peak_time_et": None, "peak_source": None,
           "sanity_check_passed": None,
           # Tomorrow, because a briefing read in the evening should say when UV
           # will next matter rather than when it stopped mattering. The hourly
           # series already spans several days; only today was ever read out of it.
           "tomorrow": {"date": None, "peak_uvi": None, "peak_time_et": None,
                        "peak_time_iso": None,
                        "above_3_time_et": None, "below_3_time_et": None,
                        "above_3_iso": None, "below_3_iso": None}}

    now_local = datetime.now(TZ)
    today_local = now_local.date()

    # ── current reading: currentuvindex.com, falling back to Open-Meteo's hour ──
    live = fetch_json(f"https://currentuvindex.com/api/v1/uvi?latitude={LAT}&longitude={LON}")
    if live:
        out["current_uvi"] = (live.get("now") or {}).get("uvi")
    else:
        errors.append("currentuvindex.com unavailable — current UV from Open-Meteo hourly")

    # ── full-day hourly series from Open-Meteo ──────────────────────────────────
    above = []
    try:
        hourly = (om or {}).get("hourly") or {}
        times, uvs = hourly.get("time") or [], hourly.get("uv_index") or []
        today_pts = []
        for t_str, u in zip(times, uvs):
            t = datetime.fromisoformat(t_str).replace(tzinfo=TZ)
            if t.date() == today_local and u is not None:
                today_pts.append((t, u))

        if today_pts:
            peak_t, peak_i = _uv_peak_time(today_pts)
            out["peak_uvi"] = today_pts[peak_i][1]
            out["peak_time_et"] = peak_t.strftime("%-I:%M %p")
            out["peak_time_iso"] = peak_t.isoformat(timespec="minutes")
            out["peak_source"] = "open-meteo hourly uv_index"
            out["peak_time_precision"] = (
                "vertex of a parabola through the peak hour and its neighbours; "
                "the VALUE is the sampled or daily maximum, only the TIME is "
                "interpolated")

            above = [t for t, u in today_pts if u >= 3]
            if above:
                rise, fall = _uv3_crossings(today_pts)
                out["above_3_time_et"] = rise.strftime("%-I:%M %p")
                out["below_3_time_et"] = fall.strftime("%-I:%M %p")
                out["above_3_iso"] = rise.isoformat(timespec="minutes")
                out["below_3_iso"] = fall.isoformat(timespec="minutes")
                out["crossing_precision"] = (
                    "interpolated between hourly readings; exact to a few minutes")

            if out["current_uvi"] is None:
                cur = [(t, u) for t, u in today_pts if t <= now_local]
                if cur:
                    out["current_uvi"] = max(cur, key=lambda x: x[0])[1]

        # Open-Meteo's own daily maximum is the authority on the peak VALUE;
        # the hourly series only supplies the time it occurred.
        daily = (om or {}).get("daily") or {}
        for i, d_str in enumerate(daily.get("time") or []):
            if d_str == today_local.isoformat():
                dmax = (daily.get("uv_index_max") or [None])[i]
                if dmax is not None:
                    if out["peak_uvi"] is None or dmax > out["peak_uvi"]:
                        out["peak_uvi"] = dmax
                        out["peak_source"] = "open-meteo daily uv_index_max"
                break

        tomorrow_local = today_local + timedelta(days=1)
        tom_pts = []
        for t_str, u in zip(times, uvs):
            t = datetime.fromisoformat(t_str).replace(tzinfo=TZ)
            if t.date() == tomorrow_local and u is not None:
                tom_pts.append((t, u))
        if tom_pts:
            tp, ti = _uv_peak_time(tom_pts)
            out["tomorrow"]["date"] = tomorrow_local.isoformat()
            out["tomorrow"]["peak_uvi"] = tom_pts[ti][1]
            out["tomorrow"]["peak_time_et"] = tp.strftime("%-I:%M %p")
            out["tomorrow"]["peak_time_iso"] = tp.isoformat(timespec="minutes")
            if any(u >= 3 for _, u in tom_pts):
                rise, fall = _uv3_crossings(tom_pts)
                out["tomorrow"]["above_3_time_et"] = rise.strftime("%-I:%M %p")
                out["tomorrow"]["below_3_time_et"] = fall.strftime("%-I:%M %p")
                out["tomorrow"]["above_3_iso"] = rise.isoformat(timespec="minutes")
                out["tomorrow"]["below_3_iso"] = fall.isoformat(timespec="minutes")
        for i, d_str in enumerate((om or {}).get("daily", {}).get("time") or []):
            if d_str == tomorrow_local.isoformat():
                dmax = ((om or {}).get("daily", {}).get("uv_index_max") or [None])[i]
                if dmax is not None and (out["tomorrow"]["peak_uvi"] is None
                                         or dmax > out["tomorrow"]["peak_uvi"]):
                    out["tomorrow"]["peak_uvi"] = dmax
                break

        if out["peak_uvi"] is None:
            errors.append("UV peak unavailable — Open-Meteo returned no uv_index for today")
    except Exception as e:
        errors.append(f"UV parse error: {type(e).__name__}: {e}")
        return out

    # Sanity check against physical reality: UV crossings must fall between
    # sunrise and sunset. If they don't, the data is wrong — null it out.
    try:
        if sunrise_iso and sunset_iso and above:
            sunrise = datetime.fromisoformat(sunrise_iso).replace(tzinfo=TZ)
            sunset = datetime.fromisoformat(sunset_iso).replace(tzinfo=TZ)
            ok = (sunrise <= min(above) <= sunset) and (sunrise <= max(above) <= sunset)
            out["sanity_check_passed"] = ok
            if not ok:
                errors.append("UV crossing times failed sunrise/sunset sanity check — nulled")
                out["above_3_time_et"] = out["below_3_time_et"] = None
                out["peak_time_et"] = None
        elif above:
            out["sanity_check_passed"] = None  # couldn't verify — do not claim it passed
    except Exception as e:
        errors.append(f"UV sanity check error: {type(e).__name__}: {e}")
    return out


# ── 5. US Drought Monitor (Thursdays only; otherwise carry forward) ─────────
# The county percentages answer "how much of Montgomery County is in drought".
# The farm needs "is this ground in drought", which is a different question and
# a better one. The USDM polygons answer it: query them at the farm's own
# coordinates and the answer is one category, not a county average.
#
# Both of these services were confirmed reachable by probe_drought_sources.py.
# The first is the National Drought Mitigation Center's own layer; the second
# is Esri's Living Atlas copy, kept as a fallback because the two are unlikely
# to fail together.
DROUGHT_POINT_SERVICES = [
    ("NDMC USDM current",
     "https://services5.arcgis.com/0OTVzJS4K09zlixn/arcgis/rest/services/USDM_current/FeatureServer/0/query"),
    ("Esri Living Atlas drought intensity",
     "https://services9.arcgis.com/RHVPKKiFTONKtxq3/arcgis/rest/services/US_Drought_Intensity_v1/FeatureServer/3/query"),
]

DROUGHT_LABELS = {
    0: "Abnormally Dry (D0)",
    1: "Moderate Drought (D1)",
    2: "Severe Drought (D2)",
    3: "Extreme Drought (D3)",
    4: "Exceptional Drought (D4)",
}


def _dm_value(attrs):
    """Pull the drought class out of an attribute bag without guessing wildly.

    The two services do not name the field identically, and neither promises
    to keep the name forever, so match on the name rather than on position.
    An unrecognised bag returns None — which reads as "not known", not as
    "no drought". Those are different facts and SPEC 2.2 forbids conflating
    them.
    """
    for key in ("dm", "DM", "drought_class", "gridcode", "GRIDCODE"):
        if key in attrs and attrs[key] is not None:
            try:
                v = int(attrs[key])
            except (TypeError, ValueError):
                continue
            if 0 <= v <= 4:
                return v
    return None


def get_drought_at_point():
    """The drought class covering the farm itself, or None if nothing covers it.

    A point outside every polygon is a real answer: no drought here. That is
    reported as category None with in_drought False, and is not the same as a
    failed lookup, which reports available False.
    """
    out = {"available": False, "category": None, "label": None,
           "in_drought": None, "source": None, "lat": LAT, "lon": LON}

    params = urllib.parse.urlencode({
        "geometry": f"{LON},{LAT}",
        "geometryType": "esriGeometryPoint",
        "inSR": "4326",
        "spatialRel": "esriSpatialRelIntersects",
        "outFields": "*",
        "returnGeometry": "false",
        "f": "json",
    })

    for name, base in DROUGHT_POINT_SERVICES:
        data = fetch_json(f"{base}?{params}")
        if not data or "error" in data:
            continue
        features = data.get("features")
        if features is None:
            continue

        out["available"] = True
        out["source"] = name

        # Polygons nest: a point in D2 also sits inside D1 and D0. The worst
        # class that covers the point is the one that describes it.
        classes = [c for c in (_dm_value(f.get("attributes") or {}) for f in features)
                   if c is not None]
        if not features:
            out["in_drought"] = False
            out["label"] = "No drought or abnormal dryness at the farm"
            return out
        if not classes:
            # Something came back but nothing recognisable in it. Say so rather
            # than reporting the absence of a class as the absence of drought.
            out["available"] = False
            out["source"] = None
            errors.append(f"Drought point query ({name}): no drought class field in response")
            continue

        worst = max(classes)
        out["category"] = f"D{worst}"
        out["label"] = DROUGHT_LABELS[worst]
        out["in_drought"] = True
        return out

    if not out["available"]:
        errors.append("Drought point query: no service returned a usable answer")
    return out


# The published Maryland map, so the farm's corner of the county can be looked
# at rather than averaged into a percentage. Confirmed reachable by
# probe_drought_sources.py.
DROUGHT_MAP_URL = "https://droughtmonitor.unl.edu/data/png/{d}/{d}_MD_trd.png"
DROUGHT_MAP_FILE = "drought_map_md.png"
DROUGHT_MAP_META = "drought_map_md.json"
DROUGHT_MAP_CREDIT = ("U.S. Drought Monitor, a joint product of the National Drought "
                      "Mitigation Center at UNL, USDA and NOAA")


def update_drought_map(week_ending):
    """Keep a local copy of the current Maryland map. Returns its metadata.

    The map changes once a week, so this downloads only when the map date
    moves. Twice-daily runs otherwise touch nothing, which keeps a binary file
    out of all but one commit a week.
    """
    meta_path = Path(DROUGHT_MAP_META)
    try:
        have = json.loads(meta_path.read_text())
    except Exception:
        have = {}

    # The USDM names its files by the map's valid date, a Tuesday. The county
    # API reports the week ending, six days later. Derive the one from the
    # other rather than keeping two schedules in step by hand.
    dates = []
    if week_ending:
        try:
            d = datetime.strptime(week_ending[:10], "%Y-%m-%d").date() - timedelta(days=6)
            dates.append(d)
        except ValueError:
            pass
    if not dates:
        d = datetime.now(TZ).date()
        d -= timedelta(days=(d.weekday() - 1) % 7)      # back to Tuesday
        dates.append(d)
    # Thursday morning the new map may not be published yet. Fall back a week
    # rather than leaving the farm with no map at all.
    dates.append(dates[0] - timedelta(days=7))

    for d in dates:
        stamp = d.strftime("%Y%m%d")
        if have.get("map_date") == stamp and Path(DROUGHT_MAP_FILE).exists():
            return have                                  # already current

        blob = fetch_bytes(DROUGHT_MAP_URL.format(d=stamp))
        if not blob or not blob.startswith(b"\x89PNG"):
            continue

        meta = {
            "map_date": stamp,
            "valid": d.isoformat(),
            "file": DROUGHT_MAP_FILE,
            "source_url": DROUGHT_MAP_URL.format(d=stamp),
            "credit": DROUGHT_MAP_CREDIT,
            "fetched_et": datetime.now(TZ).isoformat(timespec="seconds"),
        }
        try:
            Path(DROUGHT_MAP_FILE).write_bytes(blob)
            meta_path.write_text(json.dumps(meta, indent=2) + "\n")
            print(f"Drought map updated to {d.isoformat()} ({len(blob):,} bytes)")
            return meta
        except Exception as e:
            errors.append(f"Drought map write error: {type(e).__name__}: {e}")
            return have

    errors.append("Drought map: no published map found for the current or previous week")
    return have


def get_drought(previous):
    today = datetime.now(TZ)
    is_thursday = today.weekday() == 3
    prev_block = (previous or {}).get("drought_status")

    if not is_thursday and prev_block:
        prev_block["carried_forward"] = True
        return prev_block

    out = {"source": "US Drought Monitor", "county": "Montgomery County MD",
           "fips": FIPS, "week_ending": None, "d0_pct": None, "d1_pct": None,
           "d2_pct": None, "d3_pct": None, "d4_pct": None,
           "status_summary": None, "carried_forward": False}

    # This API is finicky about date format: use NO leading zeros (7/2/2026,
    # not 07/02/2026) to match the format that returns data. Window is 21 days
    # so there are always 2-3 weekly records to fall back on — important because
    # the scheduled Thursday-morning run happens before the new map is released
    # (USDM publishes Thursdays ~noon Central); the evening run picks up the fresh one.
    start_dt = today - timedelta(days=21)
    end = f"{today.month}/{today.day}/{today.year}"
    start = f"{start_dt.month}/{start_dt.day}/{start_dt.year}"
    url = ("https://usdmdataservices.unl.edu/api/CountyStatistics/"
           f"GetDroughtSeverityStatisticsByAreaPercent"
           f"?aoi={FIPS}&startdate={start}&enddate={end}&statisticsType=1")

    # Endpoint returns CSV by default (proven-reliable format). Parse it directly.
    text = fetch_text(url)
    if not text:
        errors.append("Drought Monitor: no response from API")
        if prev_block:
            prev_block["carried_forward"] = True
            return prev_block
        return out

    def _pct(v):
        try:
            return float(v)
        except (TypeError, ValueError):
            return None

    try:
        rows = [r for r in csv.DictReader(io.StringIO(text)) if r.get("ValidEnd")]
        if not rows:
            errors.append("Drought Monitor returned no data rows for the query window "
                          f"({start}–{end}) — check date range/params")
            if prev_block:
                prev_block["carried_forward"] = True
                return prev_block
            return out

        # Pick the most recent week by ValidEnd (ISO strings sort correctly).
        latest = max(rows, key=lambda r: r.get("ValidEnd", ""))
        out["week_ending"] = latest.get("ValidEnd") or latest.get("MapDate")
        out["d0_pct"] = _pct(latest.get("D0"))
        out["d1_pct"] = _pct(latest.get("D1"))
        out["d2_pct"] = _pct(latest.get("D2"))
        out["d3_pct"] = _pct(latest.get("D3"))
        out["d4_pct"] = _pct(latest.get("D4"))

        # Plain-language summary. Percentages are cumulative: D1 = % of county
        # in Moderate drought OR WORSE, etc. Highest active category wins.
        cats = [("Exceptional (D4)", out["d4_pct"]), ("Extreme (D3)", out["d3_pct"]),
                ("Severe (D2)", out["d2_pct"]), ("Moderate (D1)", out["d1_pct"]),
                ("Abnormally Dry (D0)", out["d0_pct"])]
        worst = next(((name, pct) for name, pct in cats if pct and pct > 0), None)
        if worst is None:
            out["status_summary"] = "No drought or abnormal dryness."
        else:
            name, pct = worst
            out["status_summary"] = f"{pct:.0f}% of county in {name} or worse."
    except Exception as e:
        errors.append(f"Drought Monitor parse error: {type(e).__name__}: {e}")
    return out


# ── Daily archive ────────────────────────────────────────────────────────────
HISTORY_COLUMNS = [
    "date", "temp_f", "humidity_pct", "dew_point_f", "precip_today_in",
    "soil_0cm_f", "soil_6cm_f", "soil_trend_7day",
    "precip_type_today", "nws_active_alerts",
    "uv_peak", "drought_week_ending", "drought_at_farm",
    "drought_d0_pct", "drought_d1_pct", "drought_d2_pct",
    "drought_d3_pct", "drought_d4_pct",
    "yest_date", "yest_temp_high_f", "yest_temp_low_f",
    "yest_humidity_avg_pct", "yest_wind_avg_mph",
    "yest_wind_gust_high_mph", "yest_precip_total_in",
]


def archive_history(summary):
    """Append one row per DAY to weather_history.csv. Same-day re-runs overwrite
    that day's row so the archive stays one-row-per-day and never duplicates.
    Text-only and tiny (~0.7 MB per year); safe to keep in Git forever."""
    today = summary["generated_et"][:10]  # YYYY-MM-DD
    cc = summary.get("current_conditions", {})
    soil = summary.get("soil_temperature", {})
    precip = summary.get("precipitation", {})
    nws = summary.get("nws_alerts", {})
    uv = summary.get("uv_index", {})
    dr = summary.get("drought_status", {})
    yd = summary.get("yesterday", {})

    row = {
        "date": today,
        "temp_f": cc.get("temp_f"),
        "humidity_pct": cc.get("humidity_pct"),
        "dew_point_f": cc.get("dew_point_f"),
        "precip_today_in": cc.get("precip_today_in"),
        "soil_0cm_f": soil.get("surface_0cm_f"),
        "soil_6cm_f": soil.get("depth_6cm_f"),
        "soil_trend_7day": soil.get("trend_7day"),
        "precip_type_today": precip.get("type_today"),
        "nws_active_alerts": nws.get("active_count"),
        "uv_peak": uv.get("peak_uvi"),
        "drought_week_ending": dr.get("week_ending"),
        # "D0".."D4" when a polygon covers the farm, "none" when the lookup
        # succeeded and none did, blank when the lookup itself failed.
        "drought_at_farm": (
            (dr.get("at_farm") or {}).get("category")
            or ("none" if (dr.get("at_farm") or {}).get("in_drought") is False else None)),
        "drought_d0_pct": dr.get("d0_pct"),
        "drought_d1_pct": dr.get("d1_pct"),
        "drought_d2_pct": dr.get("d2_pct"),
        "drought_d3_pct": dr.get("d3_pct"),
        "drought_d4_pct": dr.get("d4_pct"),
        "yest_date": yd.get("date"),
        "yest_temp_high_f": yd.get("temp_high_f"),
        "yest_temp_low_f": yd.get("temp_low_f"),
        "yest_humidity_avg_pct": yd.get("humidity_avg_pct"),
        "yest_wind_avg_mph": yd.get("wind_avg_mph"),
        "yest_wind_gust_high_mph": yd.get("wind_gust_high_mph"),
        "yest_precip_total_in": yd.get("precip_total_in"),
    }

    # Read existing rows (if any), keyed by date.
    existing = {}
    try:
        with open(HISTORY_FILE, newline="") as f:
            for r in csv.DictReader(f):
                existing[r.get("date")] = r
    except FileNotFoundError:
        pass
    except Exception as e:
        errors.append(f"weather_history.csv read error: {type(e).__name__}: {e}")

    # uv_peak is a daily maximum, and a later run may legitimately revise it in
    # EITHER direction: the morning value is a forecast, the evening one is
    # closer to what the day actually did. Always keeping the higher of the two
    # would bias the archive toward forecasts. The only drop worth refusing is
    # the collapse signature of the old peak-window bug, where a run reported a
    # small fraction of the real peak (0.9 against a true 8). A real revision
    # does not halve the day's peak, so that is where the line sits. The floor
    # keeps the rule off genuinely low-UV winter days, where small absolute
    # differences cross the ratio without meaning anything.
    COLLAPSE_RATIO, GUARD_FLOOR = 0.5, 2.0
    prior = existing.get(today) or {}
    try:
        prior_peak = float(prior.get("uv_peak"))
    except (TypeError, ValueError):
        prior_peak = None

    if prior_peak is not None:
        if row["uv_peak"] is None:
            row["uv_peak"] = prior_peak          # this run has nothing; keep what we had
        elif (prior_peak >= GUARD_FLOOR
              and float(row["uv_peak"]) < prior_peak * COLLAPSE_RATIO):
            errors.append(
                f"uv_peak {row['uv_peak']} is under half the {prior_peak} already "
                f"recorded for {today} — keeping {prior_peak}; that drop is the "
                "signature of a truncated read, not a revision")
            row["uv_peak"] = prior_peak

    existing[today] = {k: ("" if row[k] is None else row[k]) for k in HISTORY_COLUMNS}

    # Write back sorted by date (chronological).
    try:
        with open(HISTORY_FILE, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=HISTORY_COLUMNS)
            w.writeheader()
            for date in sorted(existing):
                w.writerow(existing[date])
        print(f"Archived {today} to {HISTORY_FILE} ({len(existing)} days total)")
    except Exception as e:
        errors.append(f"weather_history.csv write error: {type(e).__name__}: {e}")


def build_hourly_ahead(om, now_local):
    """Hour-by-hour temperature and UV from now to the end of tomorrow.

    The summary is written twice a day; a briefing may be read six hours later.
    Anything the summary decides about "what is still ahead" is therefore stale
    the moment it is written, so it decides nothing — it carries the raw hours
    and lets whoever reads it work out what is ahead of THEM. That is the same
    division as everywhere else here: this file fetches, something later
    interprets.
    """
    out = {"source": "Open-Meteo", "generated_et": now_local.isoformat(timespec="seconds"),
           "note": "From the run time to the end of tomorrow. Filter to hours after "
                   "the moment you are reading, not after generated_et.",
           "hours": []}
    try:
        hourly = (om or {}).get("hourly") or {}
        times = hourly.get("time") or []
        temps = hourly.get("temperature_2m") or []
        uvs = hourly.get("uv_index") or []
        dews = hourly.get("dewpoint_2m") or []
        end = (now_local.date() + timedelta(days=2))
        for i, t_str in enumerate(times):
            t = datetime.fromisoformat(t_str).replace(tzinfo=TZ)
            if not (now_local.replace(minute=0, second=0, microsecond=0) <= t
                    and t.date() < end):
                continue
            out["hours"].append({
                "t": t.isoformat(timespec="minutes"),
                "temp_f": temps[i] if i < len(temps) else None,
                "uv": uvs[i] if i < len(uvs) else None,
                "dew_f": dews[i] if i < len(dews) else None,
            })
        if not out["hours"]:
            errors.append("hourly_ahead: no forecast hours returned")
    except Exception as e:
        errors.append(f"hourly_ahead parse error: {type(e).__name__}: {e}")
    return out


# ── 3-day forecast summary ───────────────────────────────────────────────────
# The farm's lows run colder than any forecast's: in the 32 days reviewed in
# forecast_bias_review_2026-12-23.md, every source's lows were 2-4°F warm, and
# the farm froze on 17 nights of which the NWS's next-day low caught 11, or 16
# with 3°F taken off (one false alarm). The owner, 2026-12-23, choosing from
# those numbers: "NWS plus colder lows". A preference with its number, measured
# on the month it was chosen from; frost and freeze are judged on the low less
# this, and the low itself is shown as forecast.
FARM_LOW_ALLOWANCE_F = 3


def build_forecast_3day(forecast_days, now_local, nws_days=None):
    """Surface the next 3 days for near-term farm decisions: precip, wind,
    frost/freeze. Reports raw numbers only — no 'good spray day' judgments;
    the operator decides. Frost <= 36F, freeze <= 32F, on the low less
    FARM_LOW_ALLOWANCE_F.

    Highs and lows are the NWS's where it gives one for the day (since
    2026-12-23, the owner's choice); otherwise Open-Meteo's, and each day says
    which in temp_max_source / temp_min_source. Rain and wind stay
    Open-Meteo's: the NWS's periods carry no rain amount."""
    nws_days = nws_days or {}
    out = {"window": "next 3 days",
           "source": "NWS highs and lows (Open-Meteo where the NWS gives none); Open-Meteo rain and wind",
           "farm_low_allowance_f": FARM_LOW_ALLOWANCE_F,
           "days": [], "precip_total_in": None,
           "any_frost": False, "any_freeze": False, "max_wind_gust_mph": None,
           "narrative": None}
    today = now_local.date().isoformat()
    upcoming = [d for d in forecast_days if d["date"] >= today][:3]
    if not upcoming:
        errors.append("3-day forecast: no upcoming days available")
        return out

    precip_total = 0.0
    precip_seen = False
    gusts = []
    for d in upcoming:
        n = nws_days.get(d["date"]) or {}
        tmax = n.get("high") if n.get("high") is not None else d.get("temp_max_f")
        tmin = n.get("low") if n.get("low") is not None else d.get("temp_min_f")
        frost_low = None if tmin is None else tmin - FARM_LOW_ALLOWANCE_F
        frost = frost_low is not None and frost_low <= 36
        freeze = frost_low is not None and frost_low <= 32
        if frost:
            out["any_frost"] = True
        if freeze:
            out["any_freeze"] = True
        p_in = d.get("precip_sum_in")
        if p_in is not None:
            precip_total += p_in
            precip_seen = True
        g = d.get("wind_gust_max_mph")
        if g is not None:
            gusts.append(g)
        out["days"].append({
            "date": d["date"],
            "precip_type": d.get("precip_type"),
            "precip_in": p_in,
            "precip_prob_pct": d.get("precip_prob_pct"),
            "temp_max_f": tmax,
            "temp_min_f": tmin,
            "temp_max_source": ("nws" if n.get("high") is not None
                                else None if tmax is None else "open-meteo"),
            "temp_min_source": ("nws" if n.get("low") is not None
                                else None if tmin is None else "open-meteo"),
            "om_temp_max_f": d.get("temp_max_f"),
            "om_temp_min_f": d.get("temp_min_f"),
            "frost_low_f": frost_low,
            "farm_low_allowance_f": FARM_LOW_ALLOWANCE_F,
            "wind_max_mph": d.get("wind_max_mph"),
            "wind_gust_max_mph": g,
            "frost": frost,
            "freeze": freeze,
        })

    out["precip_total_in"] = round(precip_total, 2) if precip_seen else None
    out["max_wind_gust_mph"] = max(gusts) if gusts else None

    # Plain-language narrative — states conditions, does not advise.
    parts = []
    if precip_seen:
        if precip_total == 0:
            parts.append("no rain expected")
        else:
            parts.append(f"{precip_total:.2f} in rain expected")
    if out["max_wind_gust_mph"] is not None:
        parts.append(f"gusts to {out['max_wind_gust_mph']:.0f} mph")
    if out["any_freeze"]:
        parts.append("FREEZE possible")
    elif out["any_frost"]:
        parts.append("frost possible")
    out["narrative"] = ("3-day outlook: " + ", ".join(parts) + "."
                        if parts else None)
    return out


# ── Assemble ─────────────────────────────────────────────────────────────────
def main():
    now_local = datetime.now(TZ)
    previous = load_previous()

    wu = get_wu()
    wu_summaries = get_wu_7day_summary()
    wu_7day = wu_7day_precip(wu_summaries)
    yesterday = wu_yesterday(wu_summaries, now_local)
    om = get_open_meteo(now_local)
    nws = get_nws_alerts()
    nws_fc = get_nws_forecast()

    # Soil temperature: most recent non-null hourly reading + 7-day trend
    soil = {"source": "Open-Meteo", "surface_0cm_f": None, "depth_6cm_f": None,
            "reading_time_et": None, "planting_threshold_f": 70,
            "threshold_reached_6cm": None, "trend_7day": None}
    forecast_days, sunrise_iso, sunset_iso = [], None, None
    precip_type_today = "unknown"
    wind_today = {"source": "Open-Meteo", "date": None, "periods": [], "narrative": None}

    if om:
        h = om.get("hourly", {})
        times = h.get("time", [])
        wind_today = build_wind_today(h, now_local)
        cur0 = latest_non_null(times, h.get("soil_temperature_0cm"), now_local)
        cur6 = latest_non_null(times, h.get("soil_temperature_6cm"), now_local)
        if cur0:
            soil["surface_0cm_f"] = cur0[1]
            soil["reading_time_et"] = cur0[0].strftime("%Y-%m-%d %-I:%M %p")
        if cur6:
            soil["depth_6cm_f"] = cur6[1]
            soil["threshold_reached_6cm"] = cur6[1] >= 70

        # 7-day 6cm trend: compare average of first vs last 24 available past hours
        s6 = [(datetime.fromisoformat(t).replace(tzinfo=TZ), v)
              for t, v in zip(times, h.get("soil_temperature_6cm") or [])
              if v is not None and datetime.fromisoformat(t).replace(tzinfo=TZ) <= now_local]
        if len(s6) >= 48:
            first_avg = sum(v for _, v in s6[:24]) / 24
            last_avg = sum(v for _, v in s6[-24:]) / 24
            diff = last_avg - first_avg
            soil["trend_7day"] = ("warming" if diff > 1.5 else
                                  "cooling" if diff < -1.5 else "steady")

        d = om.get("daily", {})
        def col(name):
            return d.get(name) or [None]*99
        for i, date in enumerate(d.get("time", [])):
            precip_mm = col("precipitation_sum")[i]
            rain_mm = col("rain_sum")[i]
            forecast_days.append({
                "date": date,
                "weathercode": col("weathercode")[i],
                "precip_type": classify_precip(col("weathercode")[i]),
                "precip_sum_mm": precip_mm,
                "precip_sum_in": round(precip_mm/25.4, 2) if precip_mm is not None else None,
                "rain_sum_mm": rain_mm,
                "rain_sum_in": round(rain_mm/25.4, 2) if rain_mm is not None else None,
                "snowfall_sum_cm": col("snowfall_sum")[i],
                "precip_prob_pct": col("precipitation_probability_max")[i],
                "temp_max_f": col("temperature_2m_max")[i],
                "temp_min_f": col("temperature_2m_min")[i],
                "wind_max_mph": col("windspeed_10m_max")[i],
                "wind_gust_max_mph": col("windgusts_10m_max")[i],
                "wind_dir_deg": col("winddirection_10m_dominant")[i],
                "wind_dir_compass": deg_to_compass(col("winddirection_10m_dominant")[i]),
            })
        today_str = now_local.strftime("%Y-%m-%d")
        for i, date in enumerate(d.get("time", [])):
            if date == today_str:
                precip_type_today = classify_precip((d.get("weathercode") or [None]*99)[i])
                sr = (d.get("sunrise") or [None]*99)[i]
                ss = (d.get("sunset") or [None]*99)[i]
                sunrise_iso, sunset_iso = sr, ss
    else:
        errors.append("Open-Meteo unavailable — soil temps and forecast are null")

    uv = get_uv(sunrise_iso, sunset_iso, om)
    drought = get_drought(previous)

    # The county figure and the farm figure are kept side by side rather than
    # one replacing the other. They answer different questions and can honestly
    # disagree: the county can be 5% in D1 while the farm sits in the other 95%.
    at_farm = get_drought_at_point()
    drought["at_farm"] = at_farm
    drought["map"] = update_drought_map(drought.get("week_ending"))
    if at_farm.get("available"):
        drought["at_farm_summary"] = (
            at_farm["label"] if at_farm["in_drought"]
            else "No drought or abnormal dryness at the farm.")
    else:
        drought["at_farm_summary"] = None

    # Precipitation block per RDBF source-selection rules
    precip = {
        "type_today": precip_type_today,
        "rule": ("rain -> Weather Underground actuals; snow/freezing rain -> "
                 "Open-Meteo ESTIMATE requiring verbal confirmation; fog is not precip"),
        "today_actual_in": wu.get("precip_today_in") if precip_type_today in ("rain", "thunderstorm", "none", "fog_not_precip") else None,
        "today_estimate_note": ("Open-Meteo estimate — confirm verbally"
                                if precip_type_today in ("snow", "freezing_rain") else None),
        "past_7day_station_actuals": wu_7day,
    }

    summary = {
        "schema_version": "1.1",
        "generated_et": now_local.isoformat(timespec="seconds"),
        "run_type": os.environ.get("RUN_TYPE", "scheduled"),
        "data_integrity": {
            "rules": "No estimated values. Missing data is null, never guessed. All times America/New_York.",
            "errors_this_run": errors,
            "open_meteo_via": OM_VIA,
        },
        "current_conditions": wu,
        "yesterday": yesterday,
        "soil_temperature": soil,
        "precipitation": precip,
        "forecast_daily": {"source": "Open-Meteo", "days": forecast_days},
        "forecast_3day": build_forecast_3day(forecast_days, now_local, nws_fc.get("days")),
        "wind_today": wind_today,
        "nws_alerts": nws,
        "nws_forecast": nws_fc,
        "uv_index": uv,
        "hourly_ahead": build_hourly_ahead(om, now_local),
        "drought_status": drought,
    }

    # Archive today's values to the permanent history BEFORE overwriting the
    # snapshot, so nothing is ever lost.
    archive_history(summary)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(summary, f, indent=2)

    print(f"Wrote {OUTPUT_FILE} at {summary['generated_et']}")
    if errors:
        print("Completed with warnings:")
        for e in errors:
            print(f"  - {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
