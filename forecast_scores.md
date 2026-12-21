# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (170 days on file, through 2026-12-20) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.7 | 3.0 | 3.1 | 3.4 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.8 | 3.2 | 3.7 | 3.7 | 5.0 | 4.9 | 5.6 | 7.6 |
| open-meteo-gfs | 2.6 | 3.3 | 3.3 | 3.3 | 3.3 | 4.3 | 5.2 | 5.9 | 7.7 |
| persistence | 5.9 | 7.4 | 8.8 | 9.4 | 9.4 | 8.6 | 8.1 | 8.5 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.8 | -1.8 | -1.9 | -2.0 | -2.1 | -1.9 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.2 | -2.7 | -3.1 | -3.0 | -3.7 | -3.6 | -3.7 | -4.8 |
| open-meteo-gfs | -2.3 | -2.9 | -2.4 | -2.8 | -2.5 | -3.8 | -4.1 | -4.7 | -5.5 |
| persistence | 1.8 | 1.2 | 1.6 | 2.2 | 2.5 | 2.6 | 2.8 | 3.1 | 4.3 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.7 | 3.5 | 3.8 | 4.1 | 5.1 | 5.2 | — |
| open-meteo-ecmwf | 4.5 | 4.5 | 4.6 | 4.7 | 4.7 | 5.1 | 5.3 | 6.1 | 6.9 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 4.8 | 5.0 | 5.3 | 5.3 | 6.0 | 8.0 |
| persistence | 5.8 | 9.0 | 9.7 | 9.5 | 9.6 | 9.7 | 8.5 | 8.5 | 9.8 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.098 | 0.071 | 0.082 | 0.076 | 0.109 | 0.124 | 0.086* | — |
| open-meteo-ecmwf | 0.049 | 0.071 | 0.067 | 0.068 | 0.061 | 0.082 | 0.087 | 0.116 | 0.181 |
| open-meteo-gfs | 0.044 | 0.078 | 0.081 | 0.071 | 0.063 | 0.073 | 0.101 | 0.115 | 0.151 |
| persistence | 0.184 | 0.358 | 0.379 | 0.369 | 0.359 | 0.317 | 0.306 | 0.311 | 0.371 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 88 | 86 | 91 | 84 | 81 | 83* | — |
| open-meteo-ecmwf | 95 | 90 | 91 | 91 | 89 | 87 | 87 | 87 | 77 |
| open-meteo-gfs | 92 | 87 | 86 | 88 | 89 | 89 | 87 | 82 | 79 |
| persistence | 82 | 64 | 62 | 63 | 64 | 68 | 69 | 69 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.07 | 0.06 | 0.09 | 0.11 | 0.13 | 0.12 | 0.08 | 0.18 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.08 | 0.08 | 0.12 | 0.18 | 0.16 |
| persistence | 0.07 | 0.14 | 0.14 | 0.13 | 0.14 | 0.13 | 0.12 | 0.11 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 38 | 67 | 66 | 65 | 64 | 63 | 62 | 6 | 0 |
| open-meteo-ecmwf | 37 | 67 | 66 | 65 | 64 | 63 | 62 | 61 | 361 |
| open-meteo-gfs | 36 | 67 | 66 | 65 | 64 | 63 | 62 | 61 | 399 |
| persistence | 38 | 67 | 66 | 65 | 64 | 63 | 62 | 61 | 399 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
