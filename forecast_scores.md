# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (167 days on file, through 2026-12-17) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.5 | 2.7 | 2.7 | 3.0 | 3.1 | 3.4 | 3.9 | 4.0* | — |
| open-meteo-ecmwf | 2.8 | 2.8 | 3.3 | 3.8 | 3.8 | 5.0 | 4.9 | 5.7 | 7.6 |
| open-meteo-gfs | 2.6 | 3.4 | 3.3 | 3.4 | 3.3 | 4.4 | 5.2 | 5.8 | 7.8 |
| persistence | 5.7 | 7.6 | 8.9 | 9.2 | 9.2 | 8.6 | 8.2 | 8.7 | 8.6 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.3 | -1.8 | -1.8 | -1.9 | -2.0 | -2.2 | -2.1 | -0.8* | — |
| open-meteo-ecmwf | -2.5 | -2.2 | -2.7 | -3.1 | -3.0 | -3.7 | -3.6 | -3.7 | -4.8 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.9 | -2.6 | -3.9 | -4.1 | -4.7 | -5.5 |
| persistence | 2.1 | 1.3 | 1.5 | 1.9 | 2.0 | 2.3 | 2.6 | 3.0 | 3.9 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.8 | 3.6 | 3.8 | 4.2 | 5.1 | 5.3 | — |
| open-meteo-ecmwf | 4.4 | 4.5 | 4.6 | 4.6 | 4.7 | 5.0 | 5.3 | 6.2 | 7.0 |
| open-meteo-gfs | 3.4 | 4.1 | 4.1 | 4.8 | 5.0 | 5.3 | 5.3 | 6.0 | 8.1 |
| persistence | 6.0 | 9.3 | 9.8 | 9.2 | 9.3 | 9.6 | 8.6 | 8.5 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.048 | 0.103 | 0.075 | 0.086 | 0.079 | 0.114 | 0.130 | 0.103* | — |
| open-meteo-ecmwf | 0.053 | 0.074 | 0.070 | 0.070 | 0.064 | 0.086 | 0.092 | 0.121 | 0.190 |
| open-meteo-gfs | 0.049 | 0.081 | 0.085 | 0.074 | 0.066 | 0.077 | 0.106 | 0.121 | 0.159 |
| persistence | 0.200 | 0.375 | 0.381 | 0.355 | 0.344 | 0.317 | 0.322 | 0.328 | 0.370 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 91 | 84 | 87 | 85 | 90 | 83 | 80 | 80* | — |
| open-meteo-ecmwf | 94 | 89 | 90 | 90 | 89 | 87 | 86 | 86 | 75 |
| open-meteo-gfs | 91 | 86 | 86 | 87 | 89 | 88 | 86 | 81 | 78 |
| persistence | 80 | 62 | 62 | 65 | 66 | 68 | 68 | 67 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.03 | 0.08 | 0.06 | 0.09 | 0.11 | 0.13 | 0.13 | 0.09 | 0.19 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.08 | 0.09 | 0.13 | 0.18 | 0.16 |
| persistence | 0.08 | 0.14 | 0.14 | 0.11 | 0.13 | 0.12 | 0.13 | 0.12 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 35 | 64 | 63 | 62 | 61 | 60 | 59 | 5 | 0 |
| open-meteo-ecmwf | 34 | 64 | 63 | 62 | 61 | 60 | 59 | 58 | 343 |
| open-meteo-gfs | 33 | 64 | 63 | 62 | 61 | 60 | 59 | 58 | 378 |
| persistence | 35 | 64 | 63 | 62 | 61 | 60 | 59 | 58 | 378 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
