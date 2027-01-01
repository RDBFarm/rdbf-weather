# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (181 days on file, through 2026-12-31) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.6 | 2.6 | 2.8 | 3.1 | 3.3 | 3.8 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.8 | 3.2 | 3.7 | 3.7 | 4.9 | 4.9 | 5.6 | 7.6 |
| open-meteo-gfs | 2.6 | 3.3 | 3.3 | 3.2 | 3.1 | 4.2 | 5.4 | 5.8 | 7.9 |
| persistence | 6.0 | 7.7 | 9.0 | 9.8 | 9.9 | 9.0 | 8.8 | 8.3 | 8.6 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.0 | -1.8 | -1.8 | -1.7 | -1.7 | -1.9 | -1.7 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.7 | -3.0 | -3.1 | -3.4 | -3.6 | -3.8 | -4.7 |
| open-meteo-gfs | -2.3 | -2.8 | -2.6 | -2.8 | -2.5 | -3.6 | -3.8 | -4.0 | -5.5 |
| persistence | 1.6 | 1.0 | 1.4 | 1.9 | 2.1 | 2.4 | 2.8 | 2.9 | 3.8 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.8 | 3.8 | 3.8 | 4.3 | 4.6 | 5.4 | 5.4 | — |
| open-meteo-ecmwf | 4.4 | 4.3 | 4.4 | 4.5 | 4.7 | 5.0 | 5.3 | 6.0 | 6.6 |
| open-meteo-gfs | 3.4 | 4.2 | 4.0 | 4.7 | 5.1 | 5.5 | 5.9 | 6.0 | 7.8 |
| persistence | 5.7 | 9.0 | 9.6 | 9.1 | 9.0 | 9.1 | 8.6 | 8.5 | 9.5 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.042 | 0.111 | 0.090 | 0.113 | 0.106 | 0.143 | 0.148 | 0.086* | — |
| open-meteo-ecmwf | 0.055 | 0.065 | 0.069 | 0.087 | 0.092 | 0.111 | 0.115 | 0.152 | 0.214 |
| open-meteo-gfs | 0.055 | 0.071 | 0.080 | 0.089 | 0.092 | 0.103 | 0.124 | 0.149 | 0.196 |
| persistence | 0.225 | 0.372 | 0.403 | 0.382 | 0.360 | 0.365 | 0.384 | 0.375 | 0.395 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 87 | 83 | 85 | 80 | 78 | 83* | — |
| open-meteo-ecmwf | 92 | 91 | 91 | 88 | 85 | 82 | 84 | 82 | 71 |
| open-meteo-gfs | 89 | 88 | 87 | 86 | 85 | 84 | 84 | 76 | 72 |
| persistence | 78 | 63 | 60 | 62 | 64 | 64 | 62 | 62 | 61 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.11 | 0.12 | 0.13 | 0.13 | 0.10 | 0.20 |
| open-meteo-gfs | 0.02 | 0.06 | 0.06 | 0.11 | 0.09 | 0.10 | 0.13 | 0.19 | 0.19 |
| persistence | 0.07 | 0.19 | 0.20 | 0.14 | 0.17 | 0.18 | 0.19 | 0.15 | 0.16 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 40 | 78 | 77 | 76 | 75 | 74 | 73 | 6 | 0 |
| open-meteo-ecmwf | 39 | 78 | 77 | 76 | 75 | 74 | 73 | 72 | 431 |
| open-meteo-gfs | 38 | 78 | 77 | 76 | 75 | 74 | 73 | 72 | 476 |
| persistence | 40 | 78 | 77 | 76 | 75 | 74 | 73 | 72 | 476 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
