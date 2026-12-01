# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (150 days on file, through 2026-11-30) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.9 | 3.3 | 3.7 | 3.8 | 4.4 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.5 | 4.0 | 4.2 | 5.1 | 5.1 | 6.0 | 7.9 |
| open-meteo-gfs | 2.7 | 3.6 | 3.8 | 4.0 | 3.7 | 4.8 | 5.9 | 6.5 | 8.3 |
| persistence | 6.1 | 7.8 | 9.1 | 10.0 | 9.7 | 9.2 | 8.6 | 9.1 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.1 | -2.2 | -2.4 | -2.5 | -2.6 | -2.6 | -1.0* | — |
| open-meteo-ecmwf | -2.9 | -2.5 | -2.9 | -3.4 | -3.2 | -3.3 | -3.3 | -4.0 | -4.7 |
| open-meteo-gfs | -2.7 | -3.1 | -3.0 | -3.6 | -3.0 | -4.2 | -4.5 | -5.7 | -6.1 |
| persistence | 2.6 | 1.1 | 1.5 | 2.2 | 2.4 | 2.9 | 3.4 | 3.5 | 4.0 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 8.0* | 3.6 | 3.5 | 3.4 | 3.8 | 4.4 | 5.2 | 5.6 | — |
| open-meteo-ecmwf | 4.6 | 4.8 | 4.9 | 5.0 | 5.0 | 5.1 | 5.6 | 6.4 | 6.9 |
| open-meteo-gfs | 3.3 | 4.3 | 3.9 | 4.8 | 5.0 | 5.2 | 5.6 | 5.9 | 8.3 |
| persistence | 4.9 | 8.2 | 9.3 | 9.1 | 9.1 | 9.2 | 8.7 | 8.8 | 10.0 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.052 | 0.101 | 0.066 | 0.048 | 0.049 | 0.089 | 0.117 | 0.000* | — |
| open-meteo-ecmwf | 0.014 | 0.045 | 0.055 | 0.039 | 0.038 | 0.064 | 0.092 | 0.110 | 0.166 |
| open-meteo-gfs | 0.066 | 0.074 | 0.063 | 0.047 | 0.048 | 0.071 | 0.100 | 0.108 | 0.139 |
| persistence | 0.143 | 0.298 | 0.283 | 0.289 | 0.295 | 0.256 | 0.262 | 0.317 | 0.336 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 90 | 85 | 89 | 91 | 95 | 86 | 83 | 100* | — |
| open-meteo-ecmwf | 100 | 94 | 93 | 96 | 93 | 91 | 86 | 88 | 79 |
| open-meteo-gfs | 85 | 85 | 89 | 93 | 91 | 86 | 88 | 85 | 81 |
| persistence | 86 | 70 | 72 | 71 | 70 | 74 | 74 | 68 | 66 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.04 | 0.03 | 0.07 | 0.10 | 0.13 | 0.12 | 0.04 | 0.16 |
| open-meteo-gfs | 0.01 | 0.03 | 0.02 | 0.08 | 0.07 | 0.08 | 0.14 | 0.20 | 0.14 |
| persistence | 0.02 | 0.11 | 0.10 | 0.09 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 21 | 47 | 46 | 45 | 44 | 43 | 42 | 1 | 0 |
| open-meteo-ecmwf | 20 | 47 | 46 | 45 | 44 | 43 | 42 | 41 | 235 |
| open-meteo-gfs | 20 | 47 | 46 | 45 | 44 | 43 | 42 | 41 | 259 |
| persistence | 21 | 47 | 46 | 45 | 44 | 43 | 42 | 41 | 259 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
