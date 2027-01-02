# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (182 days on file, through 2027-01-01) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.6 | 2.6 | 2.8 | 3.1 | 3.3 | 3.8 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.8 | 3.2 | 3.7 | 3.7 | 4.8 | 4.9 | 5.7 | 7.6 |
| open-meteo-gfs | 2.6 | 3.2 | 3.3 | 3.2 | 3.1 | 4.2 | 5.4 | 5.7 | 7.9 |
| persistence | 6.0 | 7.6 | 8.9 | 9.8 | 9.8 | 8.9 | 8.8 | 8.5 | 8.6 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.0 | -1.8 | -1.8 | -1.7 | -1.7 | -1.8 | -1.8 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.7 | -3.0 | -3.1 | -3.4 | -3.7 | -3.8 | -4.8 |
| open-meteo-gfs | -2.3 | -2.8 | -2.6 | -2.8 | -2.5 | -3.6 | -3.8 | -4.0 | -5.5 |
| persistence | 1.6 | 1.0 | 1.4 | 1.8 | 2.1 | 2.3 | 2.6 | 3.1 | 3.8 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.8 | 3.9 | 3.9 | 4.4 | 4.6 | 5.4 | 5.4 | — |
| open-meteo-ecmwf | 4.4 | 4.3 | 4.4 | 4.5 | 4.7 | 5.1 | 5.3 | 5.9 | 6.6 |
| open-meteo-gfs | 3.4 | 4.3 | 4.1 | 4.8 | 5.2 | 5.6 | 6.0 | 6.1 | 7.8 |
| persistence | 5.7 | 9.0 | 9.7 | 9.2 | 9.0 | 8.9 | 8.5 | 8.6 | 9.4 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.042 | 0.110 | 0.089 | 0.112 | 0.106 | 0.141 | 0.146 | 0.086* | — |
| open-meteo-ecmwf | 0.055 | 0.064 | 0.068 | 0.086 | 0.091 | 0.109 | 0.114 | 0.150 | 0.211 |
| open-meteo-gfs | 0.055 | 0.070 | 0.079 | 0.088 | 0.091 | 0.101 | 0.123 | 0.147 | 0.194 |
| persistence | 0.225 | 0.380 | 0.410 | 0.390 | 0.368 | 0.360 | 0.392 | 0.384 | 0.391 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 87 | 83 | 86 | 80 | 78 | 83* | — |
| open-meteo-ecmwf | 92 | 91 | 91 | 88 | 86 | 83 | 84 | 82 | 71 |
| open-meteo-gfs | 89 | 89 | 87 | 86 | 86 | 84 | 84 | 77 | 73 |
| persistence | 78 | 62 | 59 | 61 | 63 | 64 | 61 | 62 | 61 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.11 | 0.12 | 0.13 | 0.13 | 0.10 | 0.20 |
| open-meteo-gfs | 0.02 | 0.06 | 0.06 | 0.10 | 0.09 | 0.10 | 0.13 | 0.19 | 0.18 |
| persistence | 0.07 | 0.19 | 0.20 | 0.16 | 0.17 | 0.18 | 0.19 | 0.16 | 0.16 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 40 | 79 | 78 | 77 | 76 | 75 | 74 | 6 | 0 |
| open-meteo-ecmwf | 39 | 79 | 78 | 77 | 76 | 75 | 74 | 73 | 437 |
| open-meteo-gfs | 38 | 79 | 78 | 77 | 76 | 75 | 74 | 73 | 483 |
| persistence | 40 | 79 | 78 | 77 | 76 | 75 | 74 | 73 | 483 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
