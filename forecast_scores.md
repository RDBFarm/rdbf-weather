# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (152 days on file, through 2026-12-02) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.9 | 3.3 | 3.5 | 3.7 | 4.3 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.5 | 3.9 | 4.1 | 5.0 | 5.0 | 6.0 | 7.7 |
| open-meteo-gfs | 2.8 | 3.6 | 3.7 | 3.9 | 3.7 | 4.8 | 5.8 | 6.6 | 8.1 |
| persistence | 6.1 | 7.8 | 9.0 | 9.6 | 9.4 | 9.0 | 8.4 | 9.2 | 9.0 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.2 | -2.2 | -2.4 | -2.4 | -2.5 | -2.4 | -1.0* | — |
| open-meteo-ecmwf | -2.9 | -2.5 | -2.9 | -3.3 | -3.2 | -3.3 | -3.4 | -4.0 | -4.5 |
| open-meteo-gfs | -2.8 | -3.1 | -2.9 | -3.5 | -3.0 | -4.2 | -4.4 | -5.4 | -5.8 |
| persistence | 2.5 | 1.4 | 1.7 | 2.1 | 2.3 | 2.6 | 3.0 | 3.7 | 4.5 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 6.0* | 3.6 | 3.5 | 3.4 | 3.7 | 4.4 | 5.2 | 5.6 | — |
| open-meteo-ecmwf | 4.7 | 4.8 | 5.0 | 5.0 | 5.1 | 5.1 | 5.6 | 6.4 | 6.9 |
| open-meteo-gfs | 3.5 | 4.3 | 4.0 | 4.9 | 5.0 | 5.2 | 5.7 | 6.3 | 8.5 |
| persistence | 5.2 | 8.2 | 9.1 | 9.2 | 9.3 | 9.3 | 8.4 | 8.8 | 9.9 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.047 | 0.097 | 0.063 | 0.046 | 0.047 | 0.086 | 0.112 | 0.000* | — |
| open-meteo-ecmwf | 0.013 | 0.044 | 0.053 | 0.037 | 0.036 | 0.061 | 0.088 | 0.105 | 0.163 |
| open-meteo-gfs | 0.060 | 0.071 | 0.061 | 0.045 | 0.046 | 0.068 | 0.096 | 0.103 | 0.133 |
| persistence | 0.174 | 0.327 | 0.292 | 0.298 | 0.326 | 0.267 | 0.250 | 0.302 | 0.319 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 91 | 86 | 90 | 91 | 96 | 87 | 84 | 100* | — |
| open-meteo-ecmwf | 100 | 94 | 94 | 96 | 93 | 91 | 86 | 88 | 80 |
| open-meteo-gfs | 86 | 86 | 90 | 94 | 91 | 87 | 89 | 86 | 82 |
| persistence | 83 | 67 | 71 | 70 | 67 | 73 | 75 | 70 | 68 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.03 | 0.03 | 0.07 | 0.10 | 0.12 | 0.12 | 0.04 | 0.16 |
| open-meteo-gfs | 0.01 | 0.03 | 0.02 | 0.08 | 0.07 | 0.08 | 0.13 | 0.19 | 0.14 |
| persistence | 0.03 | 0.11 | 0.10 | 0.09 | 0.10 | 0.11 | 0.06 | 0.07 | 0.07 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 23 | 49 | 48 | 47 | 46 | 45 | 44 | 1 | 0 |
| open-meteo-ecmwf | 22 | 49 | 48 | 47 | 46 | 45 | 44 | 43 | 247 |
| open-meteo-gfs | 22 | 49 | 48 | 47 | 46 | 45 | 44 | 43 | 273 |
| persistence | 23 | 49 | 48 | 47 | 46 | 45 | 44 | 43 | 273 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
