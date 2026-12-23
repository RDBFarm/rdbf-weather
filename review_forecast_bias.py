#!/usr/bin/env python3
"""
Red Devil Bison Farm — Forecast bias review (farm station against Dulles)

Prints a dated review; it writes nothing unless given --md PATH.

Why it exists. On 2026-11-20 the morning ensemble log (ensemble_log.csv) showed
the farm's highs running 4-7°F warmer than forecast and its calm nights colder.
Dulles airport (KIAD) was added to the log that day, forecasts and the NWS's
official daily observations (station_obs.csv), so the forecast's own error can
be told apart from the farm station's spot. This script is that comparison,
rebuilt from the 2026-11-20 session's method (its script was kept only in a
temporary folder and was lost; the method was recovered from its transcript):

  - An ensemble row is scored when its target day has an actual. The forecast
    high is site_high_f (the highest hour of the runs' hourly average, the
    trip site's line) and the low is site_low_f, as on 2026-11-20.
  - A row counts only if the forecast was logged before 3 PM (highs) or 6 AM
    (lows) Eastern on the target day, so nothing scores a part-elapsed day.
  - Bias = forecast minus observed (+ = forecast ran warm). Miss = average
    absolute error.
  - "k needed" = the multiple of the trip site's spread that catches 80% of
    the misses; "bias out" removes each lead's average error worked out from
    the other days only (leave one day out), as on 2026-11-20.
  - Farm actuals: the station's settled daily summary (yest_* in
    weather_history.csv). Dulles actuals: station_obs.csv.
  - Calm against windy nights: the farm station's own average wind from
    midnight to 8 AM Eastern (station_readings.csv), split at its median.
    Dulles's report gives only whole-day wind, also shown.
  - The deterministic forecasters in forecast_log.csv (NWS, Open-Meteo ECMWF
    and GFS) are scored the same way for the same target days, against the
    farm only (they are logged for the farm only).

Nothing is estimated: a day missing a value is left out of that measure, and
every table says how many days it rests on.

Usage: python review_forecast_bias.py [--from YYYY-MM-DD] [--to YYYY-MM-DD] [--md PATH]
"""

import argparse
import csv
import math
import statistics as st
from collections import defaultdict
from datetime import datetime, date

ap = argparse.ArgumentParser()
ap.add_argument("--from", dest="start", default="2026-11-20")
ap.add_argument("--to", dest="end", default=None)
ap.add_argument("--md", default=None)
args = ap.parse_args()


def f(x):
    try:
        v = float(x)
        return None if v != v else v
    except (TypeError, ValueError):
        return None


def mean(xs):
    xs = [x for x in xs if x is not None]
    return st.mean(xs) if xs else None


def q80(xs):
    xs = sorted(xs)
    return xs[max(0, math.ceil(0.8 * len(xs)) - 1)] if xs else None


def fmt(v, sign=False, d=1):
    if v is None:
        return "—"
    return f"{v:+.{d}f}" if sign else f"{v:.{d}f}"


# ---- actuals -----------------------------------------------------------------
farm = {}
for r in csv.DictReader(open("weather_history.csv")):
    if r["yest_date"]:
        farm[r["yest_date"]] = dict(high=f(r["yest_temp_high_f"]), low=f(r["yest_temp_low_f"]),
                                    wind=f(r["yest_wind_avg_mph"]))
iad = {}
for r in csv.DictReader(open("station_obs.csv")):
    if r["station"] == "KIAD":
        iad[r["date"]] = dict(high=f(r["high_f"]), low=f(r["low_f"]), wind=f(r["wind_avg_mph"]))

# farm overnight wind, midnight to 8 AM Eastern, from the 5-minute readings
nw = defaultdict(list)
for r in csv.DictReader(open("station_readings.csv")):
    t = r["obs_time_et"]
    if int(t[11:13]) < 8 and f(r["wind_avg_mph"]) is not None:
        nw[t[:10]].append(f(r["wind_avg_mph"]))
night_wind = {d: st.mean(v) for d, v in nw.items() if len(v) >= 80}  # 96 readings in 8 h; ~5/6 present

end = args.end or max(set(farm) & set(iad))
days = sorted(d for d in set(farm) & set(iad) if args.start <= d <= end)

out = []
P = out.append
P(f"# Forecast bias review, farm against Dulles — {date.today().isoformat()}")
P("")
P(f"Target days {days[0]} to {days[-1]}: {len(days)} days with both the farm's and Dulles's "
  f"actuals. Made by `review_forecast_bias.py` (its docstring gives the method).")
P("")

# ---- 1. the two stations -----------------------------------------------------
hd = [farm[d]["high"] - iad[d]["high"] for d in days if farm[d]["high"] is not None]
ld = [farm[d]["low"] - iad[d]["low"] for d in days if farm[d]["low"] is not None]
P("## 1. The farm station against Dulles (farm minus Dulles, °F)")
P("")
P("| | days | average | within ±3° | range |")
P("|---|---:|---:|---:|---:|")
P(f"| Highs | {len(hd)} | {fmt(mean(hd), True)} | {sum(abs(x) <= 3 for x in hd)} | {min(hd):+.0f} to {max(hd):+.0f} |")
P(f"| Lows | {len(ld)} | {fmt(mean(ld), True)} | {sum(abs(x) <= 3 for x in ld)} | {min(ld):+.0f} to {max(ld):+.0f} |")
P("")
wd = [d for d in days if d in night_wind and farm[d]["low"] is not None]
if len(wd) >= 6:
    med = st.median(night_wind[d] for d in wd)
    calm = [farm[d]["low"] - iad[d]["low"] for d in wd if night_wind[d] <= med]
    windy = [farm[d]["low"] - iad[d]["low"] for d in wd if night_wind[d] > med]
    P(f"Lows by the farm's own wind from midnight to 8 AM (median {med:.1f} mph, {len(wd)} nights with readings):")
    P("")
    P("| Nights | count | farm minus Dulles, average | range |")
    P("|---|---:|---:|---:|")
    P(f"| Calm (≤ {med:.1f} mph) | {len(calm)} | {fmt(mean(calm), True)} | {min(calm):+.0f} to {max(calm):+.0f} |")
    P(f"| Windy (> {med:.1f} mph) | {len(windy)} | {fmt(mean(windy), True)} | {min(windy):+.0f} to {max(windy):+.0f} |")
    P("")
iw = [d for d in days if iad[d]["wind"] is not None and farm[d]["low"] is not None]
medi = st.median(iad[d]["wind"] for d in iw)
c2 = [farm[d]["low"] - iad[d]["low"] for d in iw if iad[d]["wind"] <= medi]
w2 = [farm[d]["low"] - iad[d]["low"] for d in iw if iad[d]["wind"] > medi]
P(f"Split instead by Dulles's whole-day average wind (median {medi:.1f} mph): calm days "
  f"{fmt(mean(c2), True)} ({len(c2)}), windy days {fmt(mean(w2), True)} ({len(w2)}).")
P("")
P("<details><summary>Day by day</summary>")
P("")
P("| Day | farm hi | Dulles hi | farm lo | Dulles lo | farm night wind |")
P("|---|---:|---:|---:|---:|---:|")
for d in days:
    P(f"| {d} | {fmt(farm[d]['high'], d=0)} | {fmt(iad[d]['high'], d=0)} | {fmt(farm[d]['low'], d=0)} | "
      f"{fmt(iad[d]['low'], d=0)} | {fmt(night_wind.get(d))} |")
P("")
P("</details>")
P("")


# ---- 2. ensembles at each place ----------------------------------------------
def ts(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z")


ens = list(csv.DictReader(open("ensemble_log.csv")))


def pairs(model, place, lead, dayset):
    act = farm if place == "farm" else iad
    out = []
    for r in ens:
        if r["model"] != model or r["place"] != place or int(r["lead_days"]) != lead:
            continue
        d = r["target_date"]
        if d not in dayset or d not in act:
            continue
        logged = ts(r["logged_et"])
        for kind, hr in (("high", 15), ("low", 6)):
            obs = act[d][kind]
            fc, sp = f(r[f"site_{kind}_f"]), f(r[f"site_{kind}_spread_f"])
            tgt = datetime.fromisoformat(f"{d}T{hr:02d}:00").replace(tzinfo=logged.tzinfo)
            if obs is None or fc is None or tgt < logged:
                continue
            out.append(dict(day=d, kind=kind, err=fc - obs, sp=sp))
    return out


def matched(model, lead):
    """Both places' pairs for one model and lead, kept only for (day, kind)
    that both places have, so the farm and Dulles are scored on the same days."""
    pf, pi = pairs(model, "farm", lead, dayset), pairs(model, "KIAD", lead, dayset)
    both = {(x["day"], x["kind"]) for x in pf} & {(x["day"], x["kind"]) for x in pi}
    return ([x for x in pf if (x["day"], x["kind"]) in both],
            [x for x in pi if (x["day"], x["kind"]) in both])


def k_loo(p):
    r = []
    for x in p:
        o = [y["err"] for y in p if y["kind"] == x["kind"] and y["day"] != x["day"]]
        if o and x["sp"]:
            r.append(abs(x["err"] - st.mean(o)) / x["sp"])
    return q80(r)


dayset = set(days)
MODELS = (("ncep_gefs025", "NOAA GEFS (31 runs)"), ("ecmwf_ifs025", "ECMWF ensemble (51 runs)"))
P("## 2. Ensemble forecasts: bias at each place (forecast minus observed, °F)")
P("")
P("Each lead is scored on the target days both places have (Dulles's forecasts start 2026-11-20, so longer leads have fewer days). + = the forecast ran warm. \"k needed\" is the multiple of the trip site's spread that catches 80% of misses once the bias is taken out (leave one day out).")
P("")
for model, name in MODELS:
    P(f"### {name}")
    P("")
    P("| Lead (days) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |")
    P("|---|---:|---:|---:|---:|---:|---:|---:|")
    rows = defaultdict(list)
    for L in range(1, 8):
        pf, pi = matched(model, L)
        g = lambda p, k: mean(x["err"] for x in p if x["kind"] == k)
        m = lambda p, k: mean(abs(x["err"]) for x in p if x["kind"] == k)
        rows["Highs, farm"].append(fmt(g(pf, "high"), True))
        rows["Highs, Dulles"].append(fmt(g(pi, "high"), True))
        rows["Lows, farm"].append(fmt(g(pf, "low"), True))
        rows["Lows, Dulles"].append(fmt(g(pi, "low"), True))
        rows["Miss hi, farm / Dulles"].append(f"{fmt(m(pf, 'high'))} / {fmt(m(pi, 'high'))}")
        rows["Miss lo, farm / Dulles"].append(f"{fmt(m(pf, 'low'))} / {fmt(m(pi, 'low'))}")
        rows["k needed, bias out: farm / Dulles"].append(f"{fmt(k_loo(pf))} / {fmt(k_loo(pi))}")
        rows["days (highs / lows)"].append(
            f"{len({x['day'] for x in pf if x['kind'] == 'high'})} / {len({x['day'] for x in pf if x['kind'] == 'low'})}")
    for k, v in rows.items():
        P(f"| {k} | " + " | ".join(v) + " |")
    P("")

# then and now, at the farm only (the 2026-11-20 review covered 2026-10-29 to 2026-11-19)
then = {d for d in farm if "2026-10-29" <= d <= "2026-11-19"}
P("### Then and now at the farm (forecast minus observed, °F)")
P("")
P(f"2026-11-20 review: target days 2026-10-29 to 2026-11-19. Now: {days[0]} to {days[-1]}, all farm days.")
P("")
P("| Model, measure | 1 | 2 | 3 | 4 | 5 |")
P("|---|---:|---:|---:|---:|---:|")
for model, name in MODELS:
    for kind in ("high", "low"):
        for label, ds in (("Nov 20", then), ("now", dayset)):
            cells = []
            for L in range(1, 6):
                e = [x["err"] for x in pairs(model, "farm", L, ds) if x["kind"] == kind]
                cells.append(f"{fmt(mean(e), True)} ({len(e)})" if e else "—")
            P(f"| {name.split(' (')[0]}, {'highs' if kind == 'high' else 'lows'}, {label} | " + " | ".join(cells) + " |")
P("")

# farm calm/windy split of the ensemble lows (as on 2026-11-20, but by the farm's measured night wind)
if len(wd) >= 6:
    P("Ensemble lows at the farm by the farm's measured night wind (forecast minus observed, leads 1–5 pooled):")
    P("")
    P("| Model | calm nights | windy nights |")
    P("|---|---:|---:|")
    for model, name in MODELS:
        c, w, ci, wi = [], [], [], []
        for L in range(1, 6):
            pf, pi = matched(model, L)
            for p, cc, ww in ((pf, c, w), (pi, ci, wi)):
                for x in p:
                    if x["kind"] == "low" and x["day"] in night_wind:
                        (cc if night_wind[x["day"]] <= med else ww).append(x["err"])
        P(f"| {name}, farm | {fmt(mean(c), True)} ({len(c)}) | {fmt(mean(w), True)} ({len(w)}) |")
        P(f"| {name}, Dulles | {fmt(mean(ci), True)} ({len(ci)}) | {fmt(mean(wi), True)} ({len(wi)}) |")
    P("")
    P("Counts are forecast-day pairs (one per lead per night), not separate nights.")
    P("")

# ---- 3. deterministic forecasters at the farm ---------------------------------
fl = list(csv.DictReader(open("forecast_log.csv")))
P("## 3. Each forecaster at the farm, same target days (forecast minus observed, °F)")
P("")
SRC = (("nws", "NWS"), ("open-meteo-ecmwf", "Open-Meteo ECMWF"), ("open-meteo-gfs", "Open-Meteo GFS"))
for kind in ("high", "low"):
    P(f"### {'Highs' if kind == 'high' else 'Lows'}: bias / miss")
    P("")
    P("| Source | 1 | 2 | 3 | 4 | 5 | 6 | 7 |")
    P("|---|---:|---:|---:|---:|---:|---:|---:|")
    for src, name in SRC:
        cells = []
        for L in range(1, 8):
            e = []
            seen = set()
            for r in fl:
                if r["source"] != src or int(r["lead_days"]) != L:
                    continue
                d = r["target_date"]
                if d not in dayset or (d, r["log_date"]) in seen:
                    continue
                fc, obs = f(r[f"{kind}_f"]), farm[d][kind]
                if fc is None or obs is None:
                    continue
                seen.add((d, r["log_date"]))
                e.append(fc - obs)
            cells.append(f"{fmt(mean(e), True)} / {fmt(mean([abs(x) for x in e]))} ({len(e)})" if e else "—")
        P(f"| {name} | " + " | ".join(cells) + " |")
    P("")
P("Each cell: average error / average miss (days). NWS forecasts only 7 days out, and its lows "
  "come from its overnight periods.")
P("")

text = "\n".join(out)
print(text)
if args.md:
    open(args.md, "w").write(text + "\n")
