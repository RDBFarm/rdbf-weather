# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (176 days on file, through 2026-12-26) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.6 | 2.9 | 3.1 | 3.3 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.9 | 3.3 | 3.7 | 3.7 | 4.8 | 4.9 | 5.6 | 7.7 |
| open-meteo-gfs | 2.7 | 3.3 | 3.4 | 3.3 | 3.2 | 4.2 | 5.3 | 6.0 | 8.1 |
| persistence | 6.0 | 8.0 | 9.1 | 9.7 | 9.8 | 8.7 | 8.5 | 8.3 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.9 | -1.8 | -1.8 | -1.9 | -2.0 | -1.8 | -0.8* | — |
| open-meteo-ecmwf | -2.4 | -2.3 | -2.8 | -3.1 | -3.1 | -3.5 | -3.5 | -3.6 | -4.9 |
| open-meteo-gfs | -2.4 | -2.9 | -2.6 | -2.8 | -2.4 | -3.7 | -4.0 | -4.3 | -5.7 |
| persistence | 1.5 | 1.1 | 1.2 | 1.5 | 1.6 | 1.7 | 2.0 | 2.5 | 3.7 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.9 | 3.9 | 3.8 | 4.3 | 4.5 | 5.5 | 5.5 | — |
| open-meteo-ecmwf | 4.5 | 4.5 | 4.6 | 4.6 | 4.8 | 5.0 | 5.3 | 6.1 | 6.7 |
| open-meteo-gfs | 3.4 | 4.3 | 4.1 | 4.8 | 5.1 | 5.5 | 5.8 | 6.1 | 7.9 |
| persistence | 5.7 | 9.0 | 9.5 | 9.3 | 9.3 | 9.4 | 8.6 | 8.4 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.043 | 0.104 | 0.068 | 0.089 | 0.076 | 0.114 | 0.116 | 0.086* | — |
| open-meteo-ecmwf | 0.047 | 0.065 | 0.062 | 0.063 | 0.058 | 0.079 | 0.083 | 0.116 | 0.186 |
| open-meteo-gfs | 0.043 | 0.071 | 0.075 | 0.065 | 0.059 | 0.073 | 0.095 | 0.115 | 0.164 |
| persistence | 0.205 | 0.370 | 0.403 | 0.380 | 0.371 | 0.348 | 0.353 | 0.328 | 0.379 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 89 | 86 | 90 | 84 | 82 | 83* | — |
| open-meteo-ecmwf | 95 | 90 | 92 | 92 | 90 | 87 | 88 | 87 | 75 |
| open-meteo-gfs | 92 | 88 | 88 | 89 | 90 | 88 | 88 | 81 | 76 |
| persistence | 79 | 63 | 60 | 62 | 63 | 65 | 65 | 67 | 62 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.09 | 0.11 | 0.12 | 0.12 | 0.09 | 0.20 |
| open-meteo-gfs | 0.02 | 0.04 | 0.05 | 0.10 | 0.08 | 0.08 | 0.12 | 0.18 | 0.18 |
| persistence | 0.07 | 0.17 | 0.16 | 0.14 | 0.16 | 0.15 | 0.16 | 0.13 | 0.15 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 39 | 73 | 72 | 71 | 70 | 69 | 68 | 6 | 0 |
| open-meteo-ecmwf | 38 | 73 | 72 | 71 | 70 | 69 | 68 | 67 | 400 |
| open-meteo-gfs | 37 | 73 | 72 | 71 | 70 | 69 | 68 | 67 | 441 |
| persistence | 39 | 73 | 72 | 71 | 70 | 69 | 68 | 67 | 441 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
