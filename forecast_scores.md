# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (171 days on file, through 2026-12-21) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.7 | 3.0 | 3.2 | 3.4 | 4.0 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.8 | 3.3 | 3.8 | 3.8 | 4.9 | 4.9 | 5.7 | 7.7 |
| open-meteo-gfs | 2.6 | 3.3 | 3.3 | 3.3 | 3.3 | 4.3 | 5.3 | 5.9 | 7.8 |
| persistence | 5.9 | 7.6 | 8.8 | 9.4 | 9.4 | 8.6 | 8.0 | 8.4 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.9 | -1.8 | -1.9 | -2.0 | -2.2 | -2.0 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.2 | -2.8 | -3.2 | -3.0 | -3.7 | -3.6 | -3.8 | -4.9 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.8 | -2.5 | -3.8 | -4.3 | -4.8 | -5.6 |
| persistence | 1.8 | 1.0 | 1.5 | 2.0 | 2.3 | 2.6 | 2.8 | 3.0 | 4.2 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.7 | 3.5 | 3.8 | 4.1 | 5.0 | 5.2 | — |
| open-meteo-ecmwf | 4.5 | 4.6 | 4.6 | 4.7 | 4.7 | 5.1 | 5.3 | 6.1 | 6.9 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 4.8 | 5.1 | 5.3 | 5.3 | 5.9 | 8.0 |
| persistence | 5.8 | 8.9 | 9.6 | 9.4 | 9.5 | 9.7 | 8.7 | 8.4 | 9.8 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.097 | 0.070 | 0.081 | 0.074 | 0.107 | 0.122 | 0.086* | — |
| open-meteo-ecmwf | 0.049 | 0.070 | 0.066 | 0.067 | 0.060 | 0.080 | 0.086 | 0.114 | 0.178 |
| open-meteo-gfs | 0.044 | 0.077 | 0.080 | 0.070 | 0.062 | 0.072 | 0.099 | 0.114 | 0.150 |
| persistence | 0.184 | 0.353 | 0.373 | 0.364 | 0.354 | 0.328 | 0.317 | 0.306 | 0.367 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 88 | 86 | 91 | 84 | 81 | 83* | — |
| open-meteo-ecmwf | 95 | 90 | 91 | 91 | 89 | 88 | 87 | 87 | 77 |
| open-meteo-gfs | 92 | 87 | 87 | 88 | 89 | 89 | 87 | 82 | 79 |
| persistence | 82 | 65 | 63 | 64 | 65 | 67 | 68 | 69 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.07 | 0.06 | 0.08 | 0.11 | 0.13 | 0.12 | 0.08 | 0.19 |
| open-meteo-gfs | 0.02 | 0.03 | 0.04 | 0.07 | 0.08 | 0.08 | 0.12 | 0.17 | 0.16 |
| persistence | 0.07 | 0.14 | 0.14 | 0.13 | 0.14 | 0.14 | 0.13 | 0.11 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 38 | 68 | 67 | 66 | 65 | 64 | 63 | 6 | 0 |
| open-meteo-ecmwf | 37 | 68 | 67 | 66 | 65 | 64 | 63 | 62 | 368 |
| open-meteo-gfs | 36 | 68 | 67 | 66 | 65 | 64 | 63 | 62 | 406 |
| persistence | 38 | 68 | 67 | 66 | 65 | 64 | 63 | 62 | 406 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
