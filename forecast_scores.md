# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (175 days on file, through 2026-12-25) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.6 | 2.9 | 3.1 | 3.4 | 4.0 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.9 | 3.3 | 3.7 | 3.7 | 4.9 | 4.8 | 5.6 | 7.7 |
| open-meteo-gfs | 2.6 | 3.3 | 3.3 | 3.2 | 3.2 | 4.2 | 5.3 | 6.1 | 8.1 |
| persistence | 5.9 | 7.8 | 9.1 | 9.8 | 9.8 | 8.8 | 8.5 | 8.4 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.8 | -1.8 | -1.8 | -1.9 | -2.0 | -1.8 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.8 | -3.1 | -3.1 | -3.5 | -3.5 | -3.6 | -4.9 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.8 | -2.4 | -3.7 | -4.1 | -4.4 | -5.7 |
| persistence | 1.8 | 0.9 | 1.0 | 1.4 | 1.5 | 1.8 | 2.2 | 2.6 | 3.8 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.9 | 3.9 | 3.8 | 4.2 | 4.5 | 5.4 | 5.5 | — |
| open-meteo-ecmwf | 4.5 | 4.5 | 4.6 | 4.6 | 4.8 | 5.0 | 5.3 | 6.1 | 6.7 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 4.8 | 5.1 | 5.4 | 5.8 | 6.0 | 7.8 |
| persistence | 5.8 | 8.9 | 9.4 | 9.3 | 9.4 | 9.6 | 8.7 | 8.5 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.106 | 0.069 | 0.090 | 0.077 | 0.116 | 0.118 | 0.086* | — |
| open-meteo-ecmwf | 0.049 | 0.066 | 0.063 | 0.064 | 0.059 | 0.080 | 0.085 | 0.118 | 0.188 |
| open-meteo-gfs | 0.044 | 0.072 | 0.076 | 0.066 | 0.060 | 0.074 | 0.096 | 0.116 | 0.166 |
| persistence | 0.184 | 0.361 | 0.394 | 0.386 | 0.377 | 0.353 | 0.358 | 0.333 | 0.380 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 89 | 86 | 90 | 84 | 82 | 83* | — |
| open-meteo-ecmwf | 95 | 90 | 92 | 91 | 90 | 87 | 88 | 86 | 75 |
| open-meteo-gfs | 92 | 88 | 87 | 89 | 90 | 88 | 88 | 80 | 76 |
| persistence | 82 | 64 | 61 | 61 | 62 | 65 | 64 | 67 | 62 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.07 | 0.09 | 0.11 | 0.12 | 0.12 | 0.09 | 0.20 |
| open-meteo-gfs | 0.02 | 0.04 | 0.05 | 0.10 | 0.08 | 0.09 | 0.12 | 0.18 | 0.18 |
| persistence | 0.07 | 0.16 | 0.16 | 0.14 | 0.16 | 0.15 | 0.16 | 0.13 | 0.15 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 38 | 72 | 71 | 70 | 69 | 68 | 67 | 6 | 0 |
| open-meteo-ecmwf | 37 | 72 | 71 | 70 | 69 | 68 | 67 | 66 | 394 |
| open-meteo-gfs | 36 | 72 | 71 | 70 | 69 | 68 | 67 | 66 | 434 |
| persistence | 38 | 72 | 71 | 70 | 69 | 68 | 67 | 66 | 434 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
