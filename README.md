# RDBF

Automated data systems for **Red Devil Bison Farm** (Poolesville, MD).

This repository is the home for RDBF's farm automation. Its first component is
the **Weather Pre-Processor** — a pipeline that runs on GitHub Actions twice a
day, aggregates five free weather sources into a single file the farm debrief
can read with one request, and keeps a permanent daily history. More components
will live alongside it as the system grows; everything documented below covers
the Weather Pre-Processor.

---

## What it does

Every run, `fetch_weather.py`:

1. Fetches from five sources (see below).
2. Applies the farm's data-integrity rules (no invented values; missing data is
   null, never guessed; all times converted to Eastern).
3. Writes **`weather_summary.json`** — a fresh snapshot of current conditions,
   soil temps, forecast, alerts, UV, drought status, and yesterday's report.
4. Appends one row per day to **`weather_history.csv`** — a permanent archive
   that never loses past days.

The debrief only ever needs to read `weather_summary.json`. The CSV is for
history, trends, and charts.

---

## The five sources

| # | Source | Provides |
|---|--------|----------|
| 1 | Weather Underground station **KMDPOOLE58** | Current conditions, actual rain totals, yesterday's daily summary |
| 2 | Open-Meteo | Soil temps (0cm/6cm), precip forecast, sunrise/sunset. Asked by rdbf-app's Worker from the farm's Cloudflare account and passed to the run; the run asks directly (three tries) if none arrives. `data_integrity.open_meteo_via` says which. |
| 3 | NWS (api.weather.gov) | Active weather alerts (test messages filtered out); the forecaster's own words; and, since 2026-12-23, the 3-day outlook's highs and lows, with frost and freeze judged on the low less 3°F (`FARM_LOW_ALLOWANCE_F`; the owner's choice from `forecast_bias_review_2026-12-23.md`). Open-Meteo fills a day the NWS gives no figure for, and each day says which (`temp_max_source`, `temp_min_source`) |
| 4 | currentuvindex.com | Hourly UV forecast (converted UTC → Eastern) |
| 5 | US Drought Monitor | County drought status, FIPS 24031 (Montgomery Co MD) |

No API key is needed for sources 2–5. Source 1 (Weather Underground) requires
a key, stored as a GitHub secret named `WU_API_KEY` — never in any file.

---

## Files in this repo

| File | What it is | Who writes it |
|------|-----------|---------------|
| `fetch_weather.py` | The aggregator script | You (upload) |
| `.github/workflows/weather.yml` | The schedule + commit logic | You (upload) |
| `weather_summary.json` | Latest snapshot (overwritten each run) | The script |
| `weather_history.csv` | Permanent daily archive (append-only) | The script |
| `forecast_log.py` | Saves each day's forecasts (Open-Meteo ECMWF and GFS; NWS) | You (upload) |
| `ensemble_log.py` | Saves each morning's NOAA GEFS ensemble (31 runs, 10 days) and ECMWF ensemble (51 runs, 15 days; since 2026-10-30), for the farm and, since 2026-11-20, Dulles airport: the runs' daily highs and lows with their spread, the hourly average and spread the trip site draws, and wind, wind spread and gusts. For re-measuring the trip site's "likely range" multiples, and asking whether windy days need wider ones (since 2026-10-29) | You (upload) |
| `station_obs.py` | Saves Dulles airport's (KIAD) official daily high, low and wind from the NWS daily climate report, to score the ensemble's Dulles rows against an official station beside the farm's own (since 2026-11-20) | You (upload) |
| `station_readings.py` | Saves the farm station's own readings, about one every five minutes (temperature low, high and average in each, dew point, humidity, wind, rain), so "how long was it below freezing" is answered from the farm's station; run by the weather job (since 2026-11-25) | You (upload) |
| `station_nights.py` | One row per night (noon to noon, named by its morning) from the 5-minute readings: the low and when, minutes at or below 32°F and at or below 28°F (the owner's hard-freeze line, 2026-11-25), the span below 32°F and when it thawed; run by the weather job | You (upload) |
| `.github/workflows/backfill-readings.yml` | Fills earlier days' 5-minute readings from the station's history; manual only | You (upload) |
| `review_forecast_bias.py` | Compares the ensemble forecasts' bias at the farm and at Dulles, the farm station against Dulles's official report, and each forecaster's error at the farm, over a span of days; prints, or writes a dated review with `--md` (since 2026-12-23) | You (upload) |
| `forecast_bias_review_YYYY-MM-DD.md` | A dated run of that review, with its findings | Reference |
| `score_forecasts.py` | Scores saved forecasts against the station, by lead time | You (upload) |
| `backtest_open_meteo.py` | Scores archived model forecasts (Open-Meteo Previous Runs) against the station | You (upload) |
| `.github/workflows/forecast-log.yml` | Runs the logger and scorer twice a day | You (upload) |
| `.github/workflows/backtest.yml` | Runs the backtest; manual only | You (upload) |
| `forecast_log.csv` | Every forecast saved (append-only ledger) | The script |
| `ensemble_log.csv` | Every ensemble forecast saved (append-only ledger, one row per day, model, place and target day; place `farm` or, since 2026-11-20, `KIAD`) | The script |
| `station_obs.csv` | Dulles's official daily observations (append-only ledger, one row per day, with the NWS report's id) | The script |
| `station_readings.csv` | The farm station's 5-minute readings (append-only ledger, one row per reading keyed by its UTC time; sort by time to read, as a morning run adds the previous evening) | The script |
| `station_nights.csv` | Each night's cold, rebuilt whole from `station_readings.csv` every run; rdbf-app's weather page counts the season's freezes from it | The script |
| `forecast_scores.csv` / `.md` | Live scorecard, rebuilt from the ledger each run | The script |
| `backtest_log.csv`, `backtest_scores.csv` / `.md` | Backtest forecasts and their scorecard | The script |
| `SETUP.md` | One-time setup steps | Reference |
| `README.md` | This file | Reference |

You only ever upload/edit the first two. The bottom two are generated
automatically — do not edit them by hand.

---

## Schedule

**Started by rdbf-app's Worker** at 09:35 and 21:35 UTC — 5:35 AM and 5:35 PM
Eastern in summer, 4:35 in winter, because the times are fixed UTC and Eastern
is not. Its Cloudflare cron presses Run workflow on the minute (since
2026-09-27), so these runs are tagged `run_type: manual`. GitHub's own schedule
ran beside it as a late backup until 2026-10-18, when the owner had it removed
(none of the Worker's starts had failed). Nothing else starts this job now: a
start that does not happen waits for the next one, twelve hours later.

**Why the Worker and not GitHub's schedule.** GitHub's schedule asked for the
same times and did not get them. Measured over the fortnight to 2026-09-13, the
morning run landed 3h29m to 4h17m late and the evening run 1h28m to 2h07m
late: an average of 2h14m and a worst case of 7h14m. In practice the archive
is written around 9:40 AM and 7:20 PM Eastern. This is the same throttling
that made an hourly schedule useless — see the comment in `weather.yml`.

**So why twice a day.** Not for freshness, which this job gave up on: "now"
comes from the Worker asking the station when someone opens a page. The two
runs exist so that **a dropped or badly delayed run has a second chance the
same day**, because what this job produces is the daily archive, and an
archive has to be complete rather than current.

It is working. As at 2026-09-14 the archive holds 72 rows across 72 calendar
days: no gaps, no duplicates.

A second, weaker reason is sometimes given for the evening run — that it
catches the Drought Monitor map, which publishes Thursdays around noon
Central. True, and not the reason to keep it: that argument justifies a run on
Thursdays and this one earns its place every day. **Do not cut the evening run
to Thursdays.** The drop protection is the point and it is load-bearing.

You can also trigger a run any time: **Actions → RDBF Weather Pre-Processor →
Run workflow**.

---

## Data-integrity rules (built into the script)

- **Nothing is estimated.** If a source fails or a value is missing, it's
  written as `null` and logged in `data_integrity.errors_this_run` — never
  guessed or filled with a plausible-looking number.
- **All times are Eastern.** UTC values (UV, alerts) are converted before writing.
- **UV crossings are sanity-checked** against sunrise/sunset; impossible values
  are nulled rather than trusted.
- **Rain vs snow:** rain totals come from your station (actual); snow/freezing
  rain come from Open-Meteo and are labeled as estimates needing confirmation.
  Fog is never counted as precipitation.
- **NWS test messages are filtered** out of the real alert count (but recorded
  in `test_messages_filtered` so nothing is silently dropped).
- **History is append-only.** `weather_history.csv` keeps one row per day and
  never loses a past day. Re-running a day updates that day's row.

---

## `weather_history.csv` columns

Today's snapshot plus yesterday's verified station summary:

- **Today:** date, temp_f, humidity_pct, precip_today_in, soil_0cm_f,
  soil_6cm_f, soil_trend_7day, precip_type_today, nws_active_alerts, uv_peak
- **Drought:** drought_week_ending, drought_d0_pct … drought_d4_pct
  (cumulative — D1 = % of county in moderate drought *or worse*)
- **Yesterday (from station):** yest_date, yest_temp_high_f, yest_temp_low_f,
  yest_humidity_avg_pct, yest_wind_avg_mph, yest_wind_gust_high_mph,
  yest_precip_total_in

---

## How to update the system

1. Make edits to `fetch_weather.py` or `weather.yml`.
2. In GitHub: navigate to the file's folder, **Add file → Upload files**, drag
   the new version in (it replaces the existing one), commit to `main`.
   - `fetch_weather.py` lives in the **repo root**.
   - `weather.yml` lives in **`.github/workflows/`** — make sure the breadcrumb
     shows that folder before committing, or you'll create a stray copy.
3. **Run workflow** once to test.

**Tip:** when pasting code, make sure the file starts with its real first line
(`name:` for the workflow, `#!/usr/bin/env python3` for the script) — don't
include any Markdown code-fence markers like ```` ```yaml ````.

---

## Troubleshooting

**A run failed / no new row appeared.**
Open the failed run: Actions → click the run → **fetch-weather** job → expand
the steps. Two common cases:
- *Push rejected / merge conflict* → two runs collided. The current workflow
  handles this by syncing to the remote and regenerating; if you see an old
  rebase-based version, upload the latest `weather.yml`.
- *`Archived …` line present but no commit* → the workflow didn't stage the CSV;
  confirm the commit step includes both `weather_summary.json` and
  `weather_history.csv`.

**Drought values are null.**
The Drought Monitor query is date-format sensitive (no leading zeros) and only
publishes Thursdays. The evening run picks up the fresh map. If it's persistently
null, check `data_integrity.errors_this_run` in the JSON.

**A duplicate date appears in the CSV.**
Rare, usually from a failed-run recovery. Safe to fix by hand: edit
`weather_history.csv` on GitHub, delete the extra line, commit. Re-running the
day also refreshes it.

**Never edit `weather_summary.json` or `weather_history.csv` by hand** except to
remove a stray duplicate row — the script owns them and will overwrite/rebuild.

---

## Location constants

Set at the top of `fetch_weather.py`:
- Latitude / Longitude: 39.151, -77.462 (Poolesville, MD)
- Station: KMDPOOLE58
- County FIPS: 24031 (Montgomery County, MD)

---

*Part of the RDBF farm debrief system. The weather snapshot feeds the daily
voice debrief; the history archive feeds trend charts.*
