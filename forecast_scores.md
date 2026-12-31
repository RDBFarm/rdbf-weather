# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (180 days on file, through 2026-12-30) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.6 | 2.6 | 2.9 | 3.1 | 3.3 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.8 | 3.3 | 3.7 | 3.8 | 4.9 | 4.8 | 5.6 | 7.6 |
| open-meteo-gfs | 2.6 | 3.3 | 3.4 | 3.3 | 3.2 | 4.2 | 5.4 | 5.8 | 8.0 |
| persistence | 6.0 | 7.7 | 9.1 | 9.9 | 10.0 | 9.0 | 8.6 | 8.2 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.0 | -1.8 | -1.8 | -1.8 | -1.8 | -1.9 | -1.7 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.7 | -3.1 | -3.1 | -3.4 | -3.6 | -3.7 | -4.7 |
| open-meteo-gfs | -2.3 | -2.8 | -2.6 | -2.8 | -2.5 | -3.6 | -3.8 | -4.0 | -5.5 |
| persistence | 1.6 | 1.0 | 1.4 | 1.9 | 2.1 | 2.5 | 2.5 | 2.6 | 3.8 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.8 | 3.8 | 3.8 | 4.4 | 4.6 | 5.5 | 5.4 | — |
| open-meteo-ecmwf | 4.4 | 4.3 | 4.4 | 4.5 | 4.7 | 5.1 | 5.4 | 6.0 | 6.6 |
| open-meteo-gfs | 3.4 | 4.2 | 3.9 | 4.7 | 5.1 | 5.5 | 5.9 | 6.0 | 7.8 |
| persistence | 5.7 | 8.9 | 9.6 | 9.2 | 9.1 | 9.2 | 8.5 | 8.4 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.042 | 0.113 | 0.091 | 0.115 | 0.108 | 0.145 | 0.150 | 0.086* | — |
| open-meteo-ecmwf | 0.055 | 0.066 | 0.070 | 0.088 | 0.093 | 0.112 | 0.117 | 0.154 | 0.217 |
| open-meteo-gfs | 0.055 | 0.072 | 0.081 | 0.090 | 0.093 | 0.104 | 0.126 | 0.151 | 0.199 |
| persistence | 0.225 | 0.364 | 0.395 | 0.373 | 0.365 | 0.356 | 0.375 | 0.366 | 0.401 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 84 | 87 | 83 | 85 | 79 | 78 | 83* | — |
| open-meteo-ecmwf | 92 | 91 | 91 | 88 | 85 | 82 | 83 | 82 | 71 |
| open-meteo-gfs | 89 | 88 | 87 | 85 | 85 | 84 | 83 | 76 | 72 |
| persistence | 78 | 64 | 61 | 63 | 64 | 64 | 62 | 63 | 60 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.12 | 0.12 | 0.13 | 0.14 | 0.11 | 0.21 |
| open-meteo-gfs | 0.02 | 0.06 | 0.06 | 0.11 | 0.10 | 0.10 | 0.14 | 0.19 | 0.19 |
| persistence | 0.07 | 0.20 | 0.18 | 0.15 | 0.17 | 0.18 | 0.18 | 0.14 | 0.16 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 40 | 77 | 76 | 75 | 74 | 73 | 72 | 6 | 0 |
| open-meteo-ecmwf | 39 | 77 | 76 | 75 | 74 | 73 | 72 | 71 | 425 |
| open-meteo-gfs | 38 | 77 | 76 | 75 | 74 | 73 | 72 | 71 | 469 |
| persistence | 40 | 77 | 76 | 75 | 74 | 73 | 72 | 71 | 469 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
