# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (149 days on file, through 2026-11-29) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.8 | 3.3 | 3.7 | 3.8 | 4.5 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.5 | 3.9 | 4.1 | 5.1 | 5.0 | 6.0 | 7.9 |
| open-meteo-gfs | 2.7 | 3.6 | 3.8 | 3.9 | 3.6 | 4.9 | 5.9 | 6.5 | 8.3 |
| persistence | 6.1 | 7.9 | 9.2 | 10.1 | 9.7 | 9.3 | 8.5 | 9.2 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.2 | -2.1 | -2.3 | -2.5 | -2.6 | -2.7 | -1.0* | — |
| open-meteo-ecmwf | -2.9 | -2.5 | -2.9 | -3.3 | -3.1 | -3.3 | -3.3 | -3.9 | -4.6 |
| open-meteo-gfs | -2.7 | -3.1 | -3.0 | -3.6 | -2.9 | -4.3 | -4.7 | -5.8 | -6.1 |
| persistence | 2.6 | 1.1 | 1.6 | 2.3 | 2.8 | 3.1 | 3.2 | 3.5 | 4.0 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 8.0* | 3.5 | 3.4 | 3.4 | 3.8 | 4.4 | 5.2 | 5.7 | — |
| open-meteo-ecmwf | 4.6 | 4.9 | 5.0 | 5.0 | 5.1 | 5.2 | 5.7 | 6.5 | 6.9 |
| open-meteo-gfs | 3.3 | 4.3 | 3.9 | 4.9 | 5.0 | 5.3 | 5.7 | 5.9 | 8.4 |
| persistence | 4.9 | 8.2 | 9.5 | 9.3 | 8.9 | 9.1 | 8.8 | 8.8 | 10.0 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.052 | 0.083 | 0.067 | 0.045 | 0.047 | 0.089 | 0.101 | 0.000* | — |
| open-meteo-ecmwf | 0.014 | 0.046 | 0.056 | 0.038 | 0.037 | 0.063 | 0.082 | 0.096 | 0.154 |
| open-meteo-gfs | 0.066 | 0.075 | 0.065 | 0.047 | 0.045 | 0.065 | 0.087 | 0.089 | 0.123 |
| persistence | 0.143 | 0.283 | 0.289 | 0.295 | 0.279 | 0.238 | 0.244 | 0.300 | 0.317 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 90 | 87 | 89 | 91 | 95 | 86 | 85 | 100* | — |
| open-meteo-ecmwf | 100 | 93 | 93 | 95 | 93 | 90 | 88 | 90 | 81 |
| open-meteo-gfs | 85 | 85 | 89 | 93 | 91 | 88 | 90 | 88 | 83 |
| persistence | 86 | 72 | 71 | 70 | 72 | 76 | 76 | 70 | 68 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.04 | 0.03 | 0.07 | 0.10 | 0.13 | 0.12 | 0.04 | 0.16 |
| open-meteo-gfs | 0.01 | 0.02 | 0.02 | 0.08 | 0.07 | 0.08 | 0.14 | 0.20 | 0.14 |
| persistence | 0.02 | 0.10 | 0.10 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 21 | 46 | 45 | 44 | 43 | 42 | 41 | 1 | 0 |
| open-meteo-ecmwf | 20 | 46 | 45 | 44 | 43 | 42 | 41 | 40 | 229 |
| open-meteo-gfs | 20 | 46 | 45 | 44 | 43 | 42 | 41 | 40 | 252 |
| persistence | 21 | 46 | 45 | 44 | 43 | 42 | 41 | 40 | 252 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
