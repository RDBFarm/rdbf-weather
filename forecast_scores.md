# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (173 days on file, through 2026-12-23) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.6 | 3.0 | 3.1 | 3.3 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.9 | 3.4 | 3.7 | 3.8 | 4.9 | 4.9 | 5.6 | 7.7 |
| open-meteo-gfs | 2.6 | 3.3 | 3.3 | 3.3 | 3.2 | 4.3 | 5.3 | 5.9 | 7.9 |
| persistence | 5.9 | 7.5 | 9.0 | 9.6 | 9.5 | 8.8 | 8.2 | 8.2 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.9 | -1.8 | -1.9 | -1.9 | -2.1 | -1.9 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.8 | -3.1 | -3.1 | -3.6 | -3.5 | -3.7 | -5.0 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.8 | -2.5 | -3.8 | -4.3 | -4.8 | -5.8 |
| persistence | 1.8 | 0.8 | 1.0 | 1.5 | 1.9 | 2.1 | 2.5 | 3.0 | 3.9 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.7 | 3.5 | 3.9 | 4.2 | 5.2 | 5.3 | — |
| open-meteo-ecmwf | 4.5 | 4.5 | 4.6 | 4.7 | 4.7 | 5.1 | 5.4 | 6.2 | 6.8 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 4.9 | 5.2 | 5.4 | 5.5 | 5.9 | 7.9 |
| persistence | 5.8 | 8.9 | 9.5 | 9.3 | 9.4 | 9.7 | 8.7 | 8.5 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.094 | 0.068 | 0.079 | 0.073 | 0.107 | 0.119 | 0.086* | — |
| open-meteo-ecmwf | 0.049 | 0.068 | 0.064 | 0.065 | 0.058 | 0.078 | 0.084 | 0.113 | 0.182 |
| open-meteo-gfs | 0.044 | 0.074 | 0.078 | 0.068 | 0.061 | 0.070 | 0.097 | 0.114 | 0.156 |
| persistence | 0.184 | 0.357 | 0.377 | 0.368 | 0.358 | 0.333 | 0.338 | 0.312 | 0.369 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 86 | 88 | 87 | 91 | 85 | 82 | 83* | — |
| open-meteo-ecmwf | 95 | 90 | 91 | 91 | 90 | 88 | 88 | 88 | 76 |
| open-meteo-gfs | 92 | 87 | 87 | 88 | 90 | 89 | 88 | 81 | 78 |
| persistence | 82 | 64 | 62 | 63 | 64 | 67 | 66 | 69 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.07 | 0.06 | 0.09 | 0.11 | 0.13 | 0.12 | 0.08 | 0.19 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.08 | 0.08 | 0.12 | 0.18 | 0.17 |
| persistence | 0.07 | 0.14 | 0.14 | 0.13 | 0.15 | 0.14 | 0.15 | 0.12 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 38 | 70 | 69 | 68 | 67 | 66 | 65 | 6 | 0 |
| open-meteo-ecmwf | 37 | 70 | 69 | 68 | 67 | 66 | 65 | 64 | 382 |
| open-meteo-gfs | 36 | 70 | 69 | 68 | 67 | 66 | 65 | 64 | 420 |
| persistence | 38 | 70 | 69 | 68 | 67 | 66 | 65 | 64 | 420 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
