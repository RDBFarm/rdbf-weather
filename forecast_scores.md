# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (147 days on file, through 2026-11-27) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.8 | 3.3 | 3.7 | 3.9 | 4.5 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.4 | 3.7 | 4.1 | 5.1 | 5.0 | 5.9 | 7.9 |
| open-meteo-gfs | 2.7 | 3.5 | 3.6 | 3.8 | 3.5 | 4.9 | 5.9 | 6.5 | 8.2 |
| persistence | 6.1 | 7.9 | 9.1 | 10.0 | 9.6 | 9.4 | 8.8 | 9.3 | 8.9 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.1 | -2.0 | -2.3 | -2.5 | -2.6 | -2.6 | -1.0* | — |
| open-meteo-ecmwf | -2.9 | -2.4 | -2.7 | -3.1 | -3.0 | -3.1 | -3.2 | -3.8 | -4.4 |
| open-meteo-gfs | -2.7 | -2.9 | -2.8 | -3.5 | -2.8 | -4.3 | -4.7 | -5.7 | -6.0 |
| persistence | 2.6 | 1.5 | 2.2 | 3.0 | 2.9 | 3.0 | 3.2 | 3.3 | 4.3 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 8.0* | 3.4 | 3.3 | 3.3 | 3.7 | 4.4 | 5.3 | 5.8 | — |
| open-meteo-ecmwf | 4.6 | 4.8 | 5.0 | 5.0 | 5.1 | 5.1 | 5.6 | 6.5 | 6.9 |
| open-meteo-gfs | 3.3 | 4.2 | 3.9 | 4.7 | 4.9 | 5.1 | 5.6 | 5.7 | 8.4 |
| persistence | 4.9 | 8.1 | 9.5 | 9.5 | 8.9 | 8.8 | 8.7 | 9.0 | 10.3 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.052 | 0.087 | 0.070 | 0.046 | 0.047 | 0.073 | 0.084 | 0.000* | — |
| open-meteo-ecmwf | 0.014 | 0.044 | 0.055 | 0.037 | 0.036 | 0.049 | 0.064 | 0.077 | 0.149 |
| open-meteo-gfs | 0.066 | 0.072 | 0.067 | 0.045 | 0.038 | 0.048 | 0.068 | 0.070 | 0.112 |
| persistence | 0.143 | 0.273 | 0.302 | 0.286 | 0.268 | 0.225 | 0.231 | 0.289 | 0.307 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 90 | 86 | 88 | 90 | 95 | 88 | 87 | 100* | — |
| open-meteo-ecmwf | 100 | 93 | 93 | 95 | 93 | 92 | 90 | 92 | 82 |
| open-meteo-gfs | 85 | 86 | 88 | 93 | 93 | 90 | 92 | 89 | 85 |
| persistence | 86 | 73 | 70 | 71 | 73 | 78 | 77 | 71 | 69 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.03 | 0.03 | 0.07 | 0.10 | 0.13 | 0.13 | 0.03 | 0.15 |
| open-meteo-gfs | 0.01 | 0.02 | 0.02 | 0.08 | 0.07 | 0.08 | 0.14 | 0.20 | 0.14 |
| persistence | 0.02 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 21 | 44 | 43 | 42 | 41 | 40 | 39 | 1 | 0 |
| open-meteo-ecmwf | 20 | 44 | 43 | 42 | 41 | 40 | 39 | 38 | 217 |
| open-meteo-gfs | 20 | 44 | 43 | 42 | 41 | 40 | 39 | 38 | 238 |
| persistence | 21 | 44 | 43 | 42 | 41 | 40 | 39 | 38 | 238 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
