# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (151 days on file, through 2026-12-01) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.9 | 3.3 | 3.6 | 3.8 | 4.4 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.5 | 4.0 | 4.2 | 5.1 | 5.0 | 5.9 | 7.7 |
| open-meteo-gfs | 2.7 | 3.6 | 3.7 | 3.9 | 3.7 | 4.8 | 5.8 | 6.5 | 8.2 |
| persistence | 6.2 | 7.9 | 9.0 | 9.8 | 9.6 | 9.1 | 8.4 | 9.3 | 8.9 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.2 | -2.2 | -2.4 | -2.4 | -2.5 | -2.5 | -1.0* | — |
| open-meteo-ecmwf | -2.9 | -2.5 | -2.9 | -3.4 | -3.2 | -3.3 | -3.3 | -4.0 | -4.6 |
| open-meteo-gfs | -2.7 | -3.1 | -3.0 | -3.6 | -3.0 | -4.2 | -4.5 | -5.4 | -5.9 |
| persistence | 2.8 | 1.3 | 1.6 | 2.2 | 2.4 | 2.7 | 3.3 | 3.9 | 4.3 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 6.5* | 3.6 | 3.5 | 3.3 | 3.7 | 4.4 | 5.2 | 5.6 | — |
| open-meteo-ecmwf | 4.6 | 4.8 | 5.0 | 5.0 | 5.0 | 5.1 | 5.5 | 6.4 | 6.8 |
| open-meteo-gfs | 3.4 | 4.2 | 3.9 | 4.8 | 5.0 | 5.2 | 5.6 | 6.2 | 8.3 |
| persistence | 5.2 | 8.0 | 9.2 | 9.2 | 9.1 | 9.1 | 8.6 | 9.0 | 9.9 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.050 | 0.099 | 0.064 | 0.047 | 0.048 | 0.087 | 0.115 | 0.000* | — |
| open-meteo-ecmwf | 0.013 | 0.044 | 0.054 | 0.038 | 0.037 | 0.062 | 0.090 | 0.108 | 0.166 |
| open-meteo-gfs | 0.063 | 0.072 | 0.062 | 0.046 | 0.047 | 0.069 | 0.098 | 0.105 | 0.136 |
| persistence | 0.182 | 0.312 | 0.277 | 0.304 | 0.311 | 0.250 | 0.256 | 0.310 | 0.327 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 91 | 85 | 89 | 91 | 96 | 86 | 84 | 100* | — |
| open-meteo-ecmwf | 100 | 94 | 94 | 96 | 93 | 91 | 86 | 88 | 79 |
| open-meteo-gfs | 86 | 85 | 89 | 93 | 91 | 86 | 88 | 86 | 82 |
| persistence | 82 | 69 | 72 | 70 | 69 | 75 | 74 | 69 | 67 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.03 | 0.03 | 0.07 | 0.10 | 0.12 | 0.12 | 0.04 | 0.16 |
| open-meteo-gfs | 0.01 | 0.03 | 0.02 | 0.08 | 0.07 | 0.08 | 0.14 | 0.20 | 0.14 |
| persistence | 0.03 | 0.11 | 0.10 | 0.09 | 0.11 | 0.07 | 0.07 | 0.07 | 0.08 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 22 | 48 | 47 | 46 | 45 | 44 | 43 | 1 | 0 |
| open-meteo-ecmwf | 21 | 48 | 47 | 46 | 45 | 44 | 43 | 42 | 241 |
| open-meteo-gfs | 21 | 48 | 47 | 46 | 45 | 44 | 43 | 42 | 266 |
| persistence | 22 | 48 | 47 | 46 | 45 | 44 | 43 | 42 | 266 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
