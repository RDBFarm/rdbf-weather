# Forecast bias review, farm against Dulles — 2026-12-23

Target days 2026-11-20 to 2026-12-21: 32 days with both the farm's and Dulles's actuals. Made by `review_forecast_bias.py` (its docstring gives the method).

## Findings (written 2026-12-23, from the tables below)

1. **The cool highs are the forecast's error, not the farm's spot.** The farm's
   highs matched Dulles's within 3°F on all 32 days (average farm minus Dulles
   −0.3°). The ensembles' highs run cool at Dulles nearly as much as at the farm
   (NOAA 1–5 days: −2.8 to −4.5° at Dulles, −3.2 to −5.0° at the farm).
2. **The cold nights are partly the farm's spot, but not a calm-night effect.**
   The farm's lows ran 2.2° colder than Dulles on average (0 to 6° colder, never
   warmer), about the same on calm and windy nights by the farm's own night wind
   (−2.3° and −2.0°). The 2026-11-20 hint that it was mostly calm nights rested
   on 8 days and does not hold over 32.
3. **The forecasts' warm lows on calm nights belong to the forecast.** NOAA's
   lows ran warm by +4.8° on calm nights and +2.2° on windy ones at the farm,
   and +3.4° and +1.4° at Dulles.
4. **Against 2026-11-20:** the ensembles' cool highs shrank by about 1–1.5°
   (NOAA 1 day −4.5° then, −3.3° now) and NOAA's warm lows grew by about 1°
   (+2.6° then, +3.7° now); ECMWF's warm lows shrank (+4.4° then, +3.6° now).
5. **The trip site's band, measured at Dulles with the bias taken out:** NOAA
   needs about 3.8, 2.4, 2.0, 1.8 and 1.6 times its spread at 1–5 days; the
   site uses 1.9, 1.8, 1.6, 1.3 and 1.3 (as listed on 2026-11-20). Not a flat
   value: too narrow within 3 days, about right at 6–7 days (1.3–1.4 needed).
6. **Best single forecaster at the farm for highs: NWS** (bias about −1°, miss
   2.3–3.0° at 1–6 days). For lows every source runs warm (+1.7 to +4.3°); NWS and
   Open-Meteo ECMWF miss least at 1–3 days (3.7–4.2°).

The method reproduces the 2026-11-20 review's numbers exactly on its own days
(NOAA highs −4.5, −5.0, −5.5, −5.7, −6.6; lows +2.6, +2.2, +2.3, +2.6, +2.3).

## 1. The farm station against Dulles (farm minus Dulles, °F)

| | days | average | within ±3° | range |
|---|---:|---:|---:|---:|
| Highs | 32 | -0.3 | 32 | -3 to +1 |
| Lows | 32 | -2.2 | 25 | -6 to +0 |

Lows by the farm's own wind from midnight to 8 AM (median 1.5 mph, 32 nights with readings):

| Nights | count | farm minus Dulles, average | range |
|---|---:|---:|---:|
| Calm (≤ 1.5 mph) | 16 | -2.3 | -6 to +0 |
| Windy (> 1.5 mph) | 16 | -2.0 | -6 to +0 |

Split instead by Dulles's whole-day average wind (median 6.5 mph): calm days -1.8 (16), windy days -2.5 (16).

<details><summary>Day by day</summary>

| Day | farm hi | Dulles hi | farm lo | Dulles lo | farm night wind |
|---|---:|---:|---:|---:|---:|
| 2026-11-20 | 70 | 70 | 30 | 31 | 0.6 |
| 2026-11-21 | 64 | 64 | 36 | 37 | 1.8 |
| 2026-11-22 | 64 | 64 | 48 | 50 | 1.9 |
| 2026-11-23 | 68 | 69 | 46 | 48 | 0.0 |
| 2026-11-24 | 51 | 51 | 27 | 33 | 5.6 |
| 2026-11-25 | 45 | 46 | 24 | 27 | 1.9 |
| 2026-11-26 | 53 | 53 | 41 | 43 | 7.8 |
| 2026-11-27 | 52 | 52 | 43 | 44 | 10.3 |
| 2026-11-28 | 57 | 60 | 33 | 38 | 3.7 |
| 2026-11-29 | 63 | 63 | 30 | 32 | 1.3 |
| 2026-11-30 | 58 | 58 | 41 | 42 | 6.1 |
| 2026-12-01 | 50 | 49 | 29 | 30 | 2.4 |
| 2026-12-02 | 55 | 55 | 25 | 27 | 0.2 |
| 2026-12-03 | 62 | 61 | 32 | 34 | 0.0 |
| 2026-12-04 | 59 | 58 | 36 | 36 | 0.5 |
| 2026-12-05 | 69 | 71 | 49 | 53 | 1.3 |
| 2026-12-06 | 59 | 58 | 48 | 51 | 1.5 |
| 2026-12-07 | 64 | 65 | 40 | 40 | 4.3 |
| 2026-12-08 | 53 | 52 | 27 | 29 | 1.9 |
| 2026-12-09 | 54 | 55 | 26 | 28 | 0.3 |
| 2026-12-10 | 50 | 51 | 36 | 38 | 1.6 |
| 2026-12-11 | 50 | 50 | 36 | 37 | 3.8 |
| 2026-12-12 | 52 | 51 | 25 | 29 | 1.3 |
| 2026-12-13 | 56 | 57 | 29 | 35 | 0.8 |
| 2026-12-14 | 59 | 60 | 47 | 48 | 1.3 |
| 2026-12-15 | 62 | 62 | 41 | 42 | 6.1 |
| 2026-12-16 | 43 | 44 | 30 | 30 | 10.3 |
| 2026-12-17 | 44 | 45 | 23 | 24 | 1.4 |
| 2026-12-18 | 49 | 49 | 26 | 26 | 0.4 |
| 2026-12-19 | 40 | 41 | 24 | 28 | 3.6 |
| 2026-12-20 | 50 | 50 | 21 | 24 | 0.5 |
| 2026-12-21 | 57 | 58 | 28 | 32 | 0.4 |

</details>

## 2. Ensemble forecasts: bias at each place (forecast minus observed, °F)

Each lead is scored on the target days both places have (Dulles's forecasts start 2026-11-20, so longer leads have fewer days). + = the forecast ran warm. "k needed" is the multiple of the trip site's spread that catches 80% of misses once the bias is taken out (leave one day out).

### NOAA GEFS (31 runs)

| Lead (days) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Highs, farm | -3.2 | -3.6 | -3.9 | -4.4 | -5.0 | -5.9 | -5.5 |
| Highs, Dulles | -2.8 | -3.2 | -3.4 | -3.9 | -4.5 | -5.4 | -5.0 |
| Lows, farm | +3.5 | +3.3 | +3.4 | +3.9 | +3.4 | +3.3 | +4.1 |
| Lows, Dulles | +2.4 | +2.3 | +2.3 | +2.8 | +2.3 | +2.4 | +3.0 |
| Miss hi, farm / Dulles | 3.9 / 3.6 | 3.9 / 3.6 | 4.1 / 3.6 | 4.5 / 4.1 | 5.2 / 4.6 | 6.0 / 5.5 | 5.7 / 5.4 |
| Miss lo, farm / Dulles | 4.3 / 3.2 | 4.1 / 3.0 | 4.1 / 3.3 | 4.6 / 3.7 | 4.6 / 3.9 | 4.8 / 4.2 | 6.0 / 5.3 |
| k needed, bias out: farm / Dulles | 4.5 / 3.8 | 3.0 / 2.4 | 2.2 / 2.0 | 1.8 / 1.8 | 1.5 / 1.6 | 1.3 / 1.3 | 1.4 / 1.4 |
| days (highs / lows) | 31 / 31 | 30 / 30 | 29 / 29 | 28 / 28 | 27 / 27 | 26 / 26 | 25 / 25 |

### ECMWF ensemble (51 runs)

| Lead (days) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Highs, farm | -2.6 | -3.4 | -4.0 | -4.3 | -5.4 | -6.5 | -6.6 |
| Highs, Dulles | -2.1 | -3.0 | -3.7 | -3.9 | -5.0 | -6.0 | -6.4 |
| Lows, farm | +3.6 | +3.6 | +3.4 | +3.4 | +3.3 | +2.7 | +2.4 |
| Lows, Dulles | +2.3 | +2.0 | +1.5 | +1.6 | +1.5 | +1.1 | +1.0 |
| Miss hi, farm / Dulles | 2.9 / 2.5 | 3.7 / 3.3 | 4.3 / 3.8 | 4.5 / 4.0 | 5.5 / 5.0 | 6.5 / 6.0 | 6.7 / 6.5 |
| Miss lo, farm / Dulles | 3.8 / 2.7 | 4.0 / 2.7 | 4.1 / 2.8 | 4.4 / 3.0 | 4.7 / 3.6 | 5.0 / 4.2 | 5.5 / 4.8 |
| k needed, bias out: farm / Dulles | 2.7 / 2.1 | 2.9 / 2.4 | 2.1 / 2.0 | 1.6 / 1.5 | 1.6 / 1.4 | 1.5 / 1.6 | 1.3 / 1.4 |
| days (highs / lows) | 26 / 26 | 25 / 25 | 24 / 24 | 23 / 23 | 22 / 22 | 21 / 21 | 20 / 20 |

### Then and now at the farm (forecast minus observed, °F)

2026-11-20 review: target days 2026-10-29 to 2026-11-19. Now: 2026-11-20 to 2026-12-21, all farm days.

| Model, measure | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| NOAA GEFS, highs, Nov 20 | -4.5 (21) | -5.0 (20) | -5.5 (19) | -5.7 (18) | -6.6 (17) |
| NOAA GEFS, highs, now | -3.3 (32) | -3.7 (32) | -4.0 (32) | -4.6 (32) | -5.1 (32) |
| NOAA GEFS, lows, Nov 20 | +2.6 (21) | +2.2 (20) | +2.3 (19) | +2.6 (18) | +2.3 (17) |
| NOAA GEFS, lows, now | +3.7 (32) | +3.6 (32) | +3.5 (32) | +3.7 (32) | +3.3 (32) |
| ECMWF ensemble, highs, Nov 20 | -3.2 (20) | -3.8 (19) | -4.2 (18) | -4.7 (17) | -4.8 (16) |
| ECMWF ensemble, highs, now | -2.7 (32) | -3.3 (32) | -4.0 (32) | -4.2 (32) | -5.0 (32) |
| ECMWF ensemble, lows, Nov 20 | +4.4 (20) | +4.1 (19) | +4.0 (18) | +4.1 (17) | +3.9 (16) |
| ECMWF ensemble, lows, now | +3.6 (32) | +3.2 (32) | +3.1 (32) | +3.1 (32) | +3.2 (32) |

Ensemble lows at the farm by the farm's measured night wind (forecast minus observed, leads 1–5 pooled):

| Model | calm nights | windy nights |
|---|---:|---:|
| NOAA GEFS (31 runs), farm | +4.8 (73) | +2.2 (72) |
| NOAA GEFS (31 runs), Dulles | +3.4 (73) | +1.4 (72) |
| ECMWF ensemble (51 runs), farm | +3.8 (59) | +3.1 (61) |
| ECMWF ensemble (51 runs), Dulles | +1.9 (59) | +1.7 (61) |

Counts are forecast-day pairs (one per lead per night), not separate nights.

## 3. Each forecaster at the farm, same target days (forecast minus observed, °F)

### Highs: bias / miss

| Source | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NWS | -1.0 / 2.5 (32) | -0.9 / 2.6 (32) | -0.8 / 2.7 (32) | -1.2 / 2.3 (32) | -1.4 / 2.7 (32) | -1.1 / 3.0 (32) | -0.8 / 4.0 (5) |
| Open-Meteo ECMWF | -1.5 / 2.6 (32) | -2.4 / 3.2 (32) | -2.7 / 3.5 (32) | -2.7 / 3.3 (32) | -3.9 / 4.6 (32) | -3.5 / 4.5 (32) | -3.6 / 5.3 (32) |
| Open-Meteo GFS | -2.2 / 2.9 (32) | -1.7 / 3.2 (32) | -1.9 / 2.9 (32) | -2.0 / 3.3 (32) | -3.2 / 4.0 (32) | -3.4 / 4.5 (32) | -4.4 / 5.7 (32) |

### Lows: bias / miss

| Source | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NWS | +3.9 / 4.1 (32) | +3.5 / 4.0 (32) | +3.0 / 3.7 (32) | +2.8 / 4.1 (32) | +2.5 / 3.8 (32) | +2.4 / 4.7 (32) | +1.7 / 4.5 (30) |
| Open-Meteo ECMWF | +4.1 / 4.2 (32) | +3.7 / 4.0 (32) | +3.3 / 4.1 (32) | +2.8 / 4.2 (32) | +2.3 / 5.1 (32) | +1.8 / 5.1 (32) | +2.2 / 5.8 (32) |
| Open-Meteo GFS | +2.9 / 4.2 (32) | +3.5 / 4.3 (32) | +3.8 / 5.0 (32) | +4.3 / 5.4 (32) | +3.5 / 5.5 (32) | +3.2 / 4.6 (32) | +3.0 / 6.1 (32) |

Each cell: average error / average miss (days). NWS forecasts only 7 days out, and its lows come from its overnight periods.

