# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (169 days on file, through 2026-12-19) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.7 | 3.0 | 3.1 | 3.4 | 4.0 | 4.0* | — |
| open-meteo-ecmwf | 2.7 | 2.8 | 3.2 | 3.7 | 3.7 | 5.0 | 4.9 | 5.7 | 7.6 |
| open-meteo-gfs | 2.5 | 3.4 | 3.3 | 3.4 | 3.3 | 4.3 | 5.1 | 5.8 | 7.7 |
| persistence | 5.8 | 7.5 | 8.9 | 9.4 | 9.3 | 8.6 | 8.2 | 8.6 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.8 | -1.8 | -1.9 | -1.9 | -2.1 | -1.9 | -0.8* | — |
| open-meteo-ecmwf | -2.4 | -2.2 | -2.7 | -3.1 | -3.0 | -3.7 | -3.5 | -3.7 | -4.7 |
| open-meteo-gfs | -2.2 | -2.9 | -2.4 | -2.8 | -2.5 | -3.8 | -4.1 | -4.6 | -5.5 |
| persistence | 2.1 | 1.3 | 1.7 | 2.4 | 2.4 | 2.5 | 2.8 | 3.1 | 4.3 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.7 | 3.5 | 3.8 | 4.2 | 5.0 | 5.3 | — |
| open-meteo-ecmwf | 4.4 | 4.5 | 4.6 | 4.7 | 4.7 | 5.0 | 5.3 | 6.1 | 6.9 |
| open-meteo-gfs | 3.3 | 4.2 | 4.0 | 4.7 | 5.0 | 5.3 | 5.3 | 6.0 | 8.0 |
| persistence | 5.8 | 9.1 | 9.8 | 9.5 | 9.4 | 9.4 | 8.5 | 8.6 | 9.7 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.045 | 0.100 | 0.072 | 0.084 | 0.077 | 0.110 | 0.126 | 0.103* | — |
| open-meteo-ecmwf | 0.050 | 0.072 | 0.068 | 0.069 | 0.062 | 0.083 | 0.089 | 0.117 | 0.183 |
| open-meteo-gfs | 0.046 | 0.079 | 0.083 | 0.072 | 0.064 | 0.074 | 0.102 | 0.117 | 0.154 |
| persistence | 0.189 | 0.364 | 0.385 | 0.375 | 0.349 | 0.306 | 0.311 | 0.317 | 0.372 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 88 | 86 | 90 | 84 | 80 | 80* | — |
| open-meteo-ecmwf | 94 | 89 | 91 | 91 | 89 | 87 | 87 | 87 | 76 |
| open-meteo-gfs | 91 | 86 | 86 | 88 | 89 | 89 | 87 | 82 | 79 |
| persistence | 81 | 64 | 62 | 62 | 65 | 69 | 69 | 68 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.03 | 0.07 | 0.06 | 0.09 | 0.11 | 0.13 | 0.12 | 0.08 | 0.19 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.08 | 0.08 | 0.12 | 0.18 | 0.16 |
| persistence | 0.07 | 0.14 | 0.14 | 0.13 | 0.14 | 0.12 | 0.12 | 0.11 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 37 | 66 | 65 | 64 | 63 | 62 | 61 | 5 | 0 |
| open-meteo-ecmwf | 36 | 66 | 65 | 64 | 63 | 62 | 61 | 60 | 355 |
| open-meteo-gfs | 35 | 66 | 65 | 64 | 63 | 62 | 61 | 60 | 392 |
| persistence | 37 | 66 | 65 | 64 | 63 | 62 | 61 | 60 | 392 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
