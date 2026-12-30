# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (179 days on file, through 2026-12-29) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.6 | 2.6 | 2.9 | 3.1 | 3.3 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.8 | 3.3 | 3.7 | 3.8 | 4.9 | 4.8 | 5.6 | 7.6 |
| open-meteo-gfs | 2.6 | 3.3 | 3.4 | 3.3 | 3.2 | 4.2 | 5.4 | 5.9 | 8.0 |
| persistence | 6.0 | 7.8 | 9.2 | 10.0 | 10.0 | 8.9 | 8.5 | 8.2 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.0 | -1.8 | -1.7 | -1.8 | -1.8 | -1.8 | -1.7 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.7 | -3.1 | -3.2 | -3.4 | -3.5 | -3.7 | -4.7 |
| open-meteo-gfs | -2.3 | -2.8 | -2.6 | -2.8 | -2.5 | -3.6 | -3.7 | -4.1 | -5.5 |
| persistence | 1.6 | 1.0 | 1.5 | 1.9 | 2.2 | 2.2 | 2.3 | 2.6 | 3.8 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.8 | 3.9 | 3.8 | 4.3 | 4.6 | 5.5 | 5.4 | — |
| open-meteo-ecmwf | 4.4 | 4.4 | 4.4 | 4.5 | 4.7 | 5.0 | 5.3 | 6.1 | 6.6 |
| open-meteo-gfs | 3.4 | 4.2 | 4.0 | 4.7 | 5.1 | 5.5 | 5.9 | 6.0 | 7.8 |
| persistence | 5.7 | 9.0 | 9.6 | 9.1 | 9.1 | 9.2 | 8.6 | 8.4 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.042 | 0.101 | 0.079 | 0.103 | 0.095 | 0.133 | 0.139 | 0.086* | — |
| open-meteo-ecmwf | 0.055 | 0.067 | 0.069 | 0.078 | 0.081 | 0.100 | 0.106 | 0.143 | 0.208 |
| open-meteo-gfs | 0.055 | 0.071 | 0.080 | 0.079 | 0.082 | 0.092 | 0.115 | 0.140 | 0.190 |
| persistence | 0.225 | 0.368 | 0.400 | 0.365 | 0.370 | 0.361 | 0.380 | 0.357 | 0.394 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 86 | 88 | 84 | 86 | 81 | 79 | 83* | — |
| open-meteo-ecmwf | 92 | 91 | 91 | 89 | 86 | 83 | 85 | 83 | 72 |
| open-meteo-gfs | 89 | 88 | 87 | 86 | 86 | 85 | 85 | 77 | 73 |
| persistence | 78 | 63 | 60 | 64 | 63 | 64 | 62 | 64 | 61 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.12 | 0.12 | 0.14 | 0.14 | 0.11 | 0.21 |
| open-meteo-gfs | 0.02 | 0.07 | 0.06 | 0.11 | 0.10 | 0.10 | 0.14 | 0.19 | 0.19 |
| persistence | 0.07 | 0.18 | 0.19 | 0.15 | 0.17 | 0.17 | 0.17 | 0.15 | 0.16 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 40 | 76 | 75 | 74 | 73 | 72 | 71 | 6 | 0 |
| open-meteo-ecmwf | 39 | 76 | 75 | 74 | 73 | 72 | 71 | 70 | 419 |
| open-meteo-gfs | 38 | 76 | 75 | 74 | 73 | 72 | 71 | 70 | 462 |
| persistence | 40 | 76 | 75 | 74 | 73 | 72 | 71 | 70 | 462 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
