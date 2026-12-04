# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (153 days on file, through 2026-12-03) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 3.0 | 3.0 | 3.0 | 3.3 | 3.5 | 3.7 | 4.2 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 3.0 | 3.5 | 4.0 | 4.1 | 5.0 | 5.0 | 5.9 | 7.7 |
| open-meteo-gfs | 3.0 | 3.6 | 3.7 | 3.8 | 3.7 | 4.8 | 5.7 | 6.5 | 8.2 |
| persistence | 6.2 | 7.9 | 8.9 | 9.5 | 9.3 | 9.0 | 8.4 | 9.4 | 8.9 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -3.0 | -2.3 | -2.3 | -2.4 | -2.4 | -2.5 | -2.4 | -1.0* | — |
| open-meteo-ecmwf | -3.0 | -2.5 | -3.0 | -3.4 | -3.1 | -3.3 | -3.4 | -4.1 | -4.6 |
| open-meteo-gfs | -2.9 | -3.2 | -3.0 | -3.5 | -3.0 | -4.2 | -4.4 | -5.4 | -5.9 |
| persistence | 2.1 | 1.1 | 1.6 | 2.1 | 2.1 | 2.3 | 2.8 | 3.2 | 4.5 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 6.0* | 3.5 | 3.5 | 3.3 | 3.7 | 4.3 | 5.2 | 5.6 | — |
| open-meteo-ecmwf | 4.7 | 4.8 | 5.0 | 5.0 | 5.0 | 5.1 | 5.5 | 6.3 | 6.8 |
| open-meteo-gfs | 3.4 | 4.3 | 4.1 | 5.0 | 5.1 | 5.3 | 5.7 | 6.3 | 8.5 |
| persistence | 5.2 | 8.1 | 9.1 | 9.0 | 9.1 | 9.3 | 8.4 | 8.8 | 9.8 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.045 | 0.095 | 0.062 | 0.045 | 0.046 | 0.084 | 0.110 | 0.000* | — |
| open-meteo-ecmwf | 0.012 | 0.043 | 0.051 | 0.036 | 0.035 | 0.059 | 0.086 | 0.103 | 0.160 |
| open-meteo-gfs | 0.058 | 0.069 | 0.060 | 0.044 | 0.045 | 0.066 | 0.094 | 0.101 | 0.130 |
| persistence | 0.167 | 0.320 | 0.306 | 0.312 | 0.319 | 0.283 | 0.267 | 0.295 | 0.311 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 86 | 90 | 92 | 96 | 87 | 84 | 100* | — |
| open-meteo-ecmwf | 100 | 94 | 94 | 96 | 94 | 91 | 87 | 89 | 80 |
| open-meteo-gfs | 87 | 86 | 90 | 94 | 91 | 87 | 89 | 86 | 82 |
| persistence | 83 | 68 | 69 | 69 | 68 | 72 | 73 | 70 | 69 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.03 | 0.03 | 0.07 | 0.10 | 0.12 | 0.12 | 0.04 | 0.16 |
| open-meteo-gfs | 0.01 | 0.03 | 0.02 | 0.08 | 0.07 | 0.07 | 0.13 | 0.19 | 0.14 |
| persistence | 0.03 | 0.11 | 0.10 | 0.09 | 0.10 | 0.10 | 0.10 | 0.07 | 0.07 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 24 | 50 | 49 | 48 | 47 | 46 | 45 | 1 | 0 |
| open-meteo-ecmwf | 23 | 50 | 49 | 48 | 47 | 46 | 45 | 44 | 254 |
| open-meteo-gfs | 23 | 50 | 49 | 48 | 47 | 46 | 45 | 44 | 280 |
| persistence | 24 | 50 | 49 | 48 | 47 | 46 | 45 | 44 | 280 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
