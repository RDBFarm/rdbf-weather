# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (155 days on file, through 2026-12-05) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.9 | 3.2 | 3.4 | 3.6 | 4.2 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.5 | 3.9 | 4.1 | 5.1 | 5.0 | 6.0 | 7.9 |
| open-meteo-gfs | 2.9 | 3.6 | 3.6 | 3.7 | 3.6 | 4.7 | 5.5 | 6.5 | 8.2 |
| persistence | 6.0 | 7.8 | 9.0 | 9.5 | 9.3 | 8.8 | 8.5 | 9.5 | 8.9 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.2 | -2.2 | -2.4 | -2.4 | -2.5 | -2.3 | -1.0* | — |
| open-meteo-ecmwf | -3.0 | -2.5 | -2.9 | -3.4 | -3.2 | -3.4 | -3.5 | -4.1 | -4.9 |
| open-meteo-gfs | -2.8 | -3.2 | -2.9 | -3.4 | -2.9 | -4.2 | -4.2 | -5.2 | -6.0 |
| persistence | 2.1 | 0.8 | 1.1 | 1.6 | 1.9 | 2.1 | 2.2 | 2.6 | 4.1 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 5.0* | 3.5 | 3.4 | 3.3 | 3.6 | 4.2 | 5.1 | 5.5 | — |
| open-meteo-ecmwf | 4.6 | 4.8 | 4.8 | 4.9 | 4.9 | 4.9 | 5.6 | 6.3 | 6.9 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 5.0 | 5.2 | 5.3 | 5.7 | 6.5 | 8.4 |
| persistence | 5.2 | 8.3 | 9.4 | 9.2 | 9.1 | 9.4 | 8.6 | 8.6 | 9.9 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.109 | 0.068 | 0.060 | 0.062 | 0.090 | 0.116 | 0.000* | — |
| open-meteo-ecmwf | 0.012 | 0.041 | 0.050 | 0.038 | 0.040 | 0.064 | 0.087 | 0.104 | 0.172 |
| open-meteo-gfs | 0.063 | 0.068 | 0.057 | 0.043 | 0.045 | 0.065 | 0.096 | 0.108 | 0.150 |
| persistence | 0.200 | 0.346 | 0.333 | 0.320 | 0.306 | 0.292 | 0.277 | 0.283 | 0.340 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 88 | 90 | 94 | 85 | 83 | 100* | — |
| open-meteo-ecmwf | 100 | 94 | 94 | 96 | 92 | 90 | 87 | 89 | 77 |
| open-meteo-gfs | 88 | 87 | 90 | 94 | 92 | 88 | 87 | 83 | 79 |
| persistence | 80 | 65 | 67 | 68 | 69 | 71 | 72 | 72 | 66 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.05 | 0.03 | 0.07 | 0.10 | 0.12 | 0.12 | 0.05 | 0.16 |
| open-meteo-gfs | 0.01 | 0.03 | 0.03 | 0.08 | 0.07 | 0.07 | 0.13 | 0.19 | 0.14 |
| persistence | 0.04 | 0.11 | 0.10 | 0.09 | 0.11 | 0.11 | 0.10 | 0.10 | 0.08 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 25 | 52 | 51 | 50 | 49 | 48 | 47 | 1 | 0 |
| open-meteo-ecmwf | 24 | 52 | 51 | 50 | 49 | 48 | 47 | 46 | 267 |
| open-meteo-gfs | 24 | 52 | 51 | 50 | 49 | 48 | 47 | 46 | 294 |
| persistence | 25 | 52 | 51 | 50 | 49 | 48 | 47 | 46 | 294 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
