# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (178 days on file, through 2026-12-28) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.6 | 2.6 | 2.9 | 3.1 | 3.3 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.9 | 3.3 | 3.8 | 3.7 | 4.8 | 4.8 | 5.5 | 7.6 |
| open-meteo-gfs | 2.6 | 3.3 | 3.4 | 3.2 | 3.1 | 4.2 | 5.4 | 6.0 | 8.0 |
| persistence | 6.0 | 7.9 | 9.3 | 10.0 | 9.9 | 8.8 | 8.5 | 8.2 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.0 | -1.8 | -1.7 | -1.8 | -1.8 | -1.8 | -1.7 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.7 | -3.1 | -3.1 | -3.3 | -3.5 | -3.6 | -4.7 |
| open-meteo-gfs | -2.3 | -2.8 | -2.6 | -2.8 | -2.4 | -3.5 | -3.7 | -4.1 | -5.6 |
| persistence | 1.6 | 1.1 | 1.5 | 2.0 | 2.0 | 2.0 | 2.2 | 2.5 | 3.8 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.8 | 3.9 | 3.8 | 4.2 | 4.5 | 5.5 | 5.4 | — |
| open-meteo-ecmwf | 4.4 | 4.4 | 4.5 | 4.6 | 4.7 | 5.0 | 5.3 | 6.0 | 6.6 |
| open-meteo-gfs | 3.4 | 4.3 | 4.0 | 4.7 | 5.2 | 5.5 | 5.9 | 6.0 | 7.8 |
| persistence | 5.7 | 9.0 | 9.5 | 9.1 | 9.2 | 9.3 | 8.6 | 8.4 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.042 | 0.101 | 0.069 | 0.094 | 0.084 | 0.123 | 0.128 | 0.086* | — |
| open-meteo-ecmwf | 0.055 | 0.066 | 0.061 | 0.068 | 0.069 | 0.089 | 0.096 | 0.132 | 0.202 |
| open-meteo-gfs | 0.055 | 0.071 | 0.074 | 0.069 | 0.069 | 0.082 | 0.107 | 0.131 | 0.182 |
| persistence | 0.225 | 0.373 | 0.392 | 0.370 | 0.375 | 0.366 | 0.371 | 0.348 | 0.389 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 89 | 85 | 88 | 82 | 80 | 83* | — |
| open-meteo-ecmwf | 92 | 91 | 92 | 90 | 88 | 85 | 86 | 84 | 73 |
| open-meteo-gfs | 89 | 88 | 88 | 88 | 88 | 86 | 86 | 78 | 74 |
| persistence | 78 | 63 | 61 | 63 | 62 | 63 | 63 | 65 | 61 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.12 | 0.12 | 0.14 | 0.14 | 0.11 | 0.21 |
| open-meteo-gfs | 0.02 | 0.06 | 0.06 | 0.11 | 0.10 | 0.10 | 0.14 | 0.19 | 0.19 |
| persistence | 0.07 | 0.18 | 0.19 | 0.15 | 0.16 | 0.17 | 0.17 | 0.15 | 0.16 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 40 | 75 | 74 | 73 | 72 | 71 | 70 | 6 | 0 |
| open-meteo-ecmwf | 39 | 75 | 74 | 73 | 72 | 71 | 70 | 69 | 412 |
| open-meteo-gfs | 38 | 75 | 74 | 73 | 72 | 71 | 70 | 69 | 455 |
| persistence | 40 | 75 | 74 | 73 | 72 | 71 | 70 | 69 | 455 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
