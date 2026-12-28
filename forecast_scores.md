# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (177 days on file, through 2026-12-27) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.6 | 2.9 | 3.1 | 3.4 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.9 | 3.3 | 3.7 | 3.7 | 4.8 | 4.8 | 5.5 | 7.7 |
| open-meteo-gfs | 2.6 | 3.3 | 3.4 | 3.3 | 3.2 | 4.2 | 5.3 | 6.0 | 8.1 |
| persistence | 6.0 | 7.9 | 9.4 | 9.9 | 9.8 | 8.8 | 8.5 | 8.2 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.0 | -1.8 | -1.8 | -1.8 | -1.8 | -1.9 | -1.7 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.7 | -3.1 | -3.0 | -3.4 | -3.5 | -3.6 | -4.8 |
| open-meteo-gfs | -2.3 | -2.9 | -2.6 | -2.8 | -2.4 | -3.6 | -3.9 | -4.3 | -5.6 |
| persistence | 1.6 | 1.1 | 1.5 | 1.8 | 1.7 | 1.9 | 2.1 | 2.4 | 3.8 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.9 | 3.9 | 3.8 | 4.2 | 4.6 | 5.5 | 5.5 | — |
| open-meteo-ecmwf | 4.4 | 4.5 | 4.5 | 4.6 | 4.7 | 5.0 | 5.3 | 6.0 | 6.6 |
| open-meteo-gfs | 3.4 | 4.3 | 4.1 | 4.8 | 5.1 | 5.5 | 5.9 | 6.1 | 7.8 |
| persistence | 5.7 | 8.9 | 9.5 | 9.2 | 9.2 | 9.3 | 8.6 | 8.3 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.042 | 0.103 | 0.070 | 0.091 | 0.079 | 0.121 | 0.122 | 0.086* | — |
| open-meteo-ecmwf | 0.055 | 0.067 | 0.061 | 0.068 | 0.066 | 0.084 | 0.090 | 0.126 | 0.195 |
| open-meteo-gfs | 0.055 | 0.072 | 0.075 | 0.069 | 0.065 | 0.078 | 0.102 | 0.124 | 0.173 |
| persistence | 0.225 | 0.365 | 0.397 | 0.375 | 0.380 | 0.357 | 0.362 | 0.338 | 0.384 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 89 | 86 | 89 | 83 | 81 | 83* | — |
| open-meteo-ecmwf | 92 | 91 | 92 | 90 | 89 | 86 | 87 | 85 | 74 |
| open-meteo-gfs | 89 | 88 | 88 | 88 | 89 | 87 | 87 | 79 | 75 |
| persistence | 78 | 64 | 60 | 62 | 62 | 64 | 64 | 66 | 62 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.09 | 0.11 | 0.12 | 0.12 | 0.09 | 0.20 |
| open-meteo-gfs | 0.02 | 0.04 | 0.05 | 0.09 | 0.08 | 0.08 | 0.12 | 0.18 | 0.17 |
| persistence | 0.07 | 0.17 | 0.17 | 0.15 | 0.15 | 0.15 | 0.16 | 0.13 | 0.15 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 40 | 74 | 73 | 72 | 71 | 70 | 69 | 6 | 0 |
| open-meteo-ecmwf | 39 | 74 | 73 | 72 | 71 | 70 | 69 | 68 | 406 |
| open-meteo-gfs | 38 | 74 | 73 | 72 | 71 | 70 | 69 | 68 | 448 |
| persistence | 40 | 74 | 73 | 72 | 71 | 70 | 69 | 68 | 448 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
