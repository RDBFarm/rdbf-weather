# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (174 days on file, through 2026-12-24) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.6 | 2.9 | 3.1 | 3.3 | 3.9 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.9 | 3.3 | 3.7 | 3.8 | 4.8 | 4.9 | 5.6 | 7.7 |
| open-meteo-gfs | 2.6 | 3.3 | 3.3 | 3.3 | 3.2 | 4.3 | 5.3 | 5.9 | 8.0 |
| persistence | 5.9 | 7.6 | 9.0 | 9.7 | 9.8 | 8.9 | 8.5 | 8.5 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.8 | -1.8 | -1.9 | -2.0 | -2.1 | -2.0 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.8 | -3.1 | -3.1 | -3.6 | -3.6 | -3.8 | -5.1 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.8 | -2.4 | -3.8 | -4.3 | -4.8 | -6.0 |
| persistence | 1.8 | 0.6 | 0.9 | 1.2 | 1.4 | 1.8 | 2.1 | 2.6 | 3.6 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.9 | 3.9 | 3.8 | 4.1 | 4.5 | 5.3 | 5.4 | — |
| open-meteo-ecmwf | 4.5 | 4.5 | 4.6 | 4.6 | 4.8 | 5.0 | 5.4 | 6.1 | 6.8 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 4.8 | 5.1 | 5.4 | 5.7 | 6.0 | 7.8 |
| persistence | 5.8 | 8.9 | 9.5 | 9.4 | 9.5 | 9.7 | 8.8 | 8.6 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.093 | 0.067 | 0.078 | 0.072 | 0.105 | 0.117 | 0.086* | — |
| open-meteo-ecmwf | 0.049 | 0.067 | 0.063 | 0.064 | 0.057 | 0.077 | 0.083 | 0.112 | 0.185 |
| open-meteo-gfs | 0.044 | 0.073 | 0.077 | 0.067 | 0.060 | 0.070 | 0.096 | 0.114 | 0.161 |
| persistence | 0.184 | 0.366 | 0.386 | 0.377 | 0.368 | 0.343 | 0.348 | 0.323 | 0.375 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 86 | 89 | 87 | 91 | 85 | 82 | 83* | — |
| open-meteo-ecmwf | 95 | 90 | 91 | 91 | 90 | 88 | 88 | 88 | 76 |
| open-meteo-gfs | 92 | 87 | 87 | 88 | 90 | 90 | 88 | 82 | 77 |
| persistence | 82 | 63 | 61 | 62 | 63 | 66 | 65 | 68 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.06 | 0.09 | 0.11 | 0.13 | 0.13 | 0.09 | 0.20 |
| open-meteo-gfs | 0.02 | 0.04 | 0.05 | 0.10 | 0.08 | 0.09 | 0.13 | 0.17 | 0.18 |
| persistence | 0.07 | 0.15 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.13 | 0.14 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 38 | 71 | 70 | 69 | 68 | 67 | 66 | 6 | 0 |
| open-meteo-ecmwf | 37 | 71 | 70 | 69 | 68 | 67 | 66 | 65 | 388 |
| open-meteo-gfs | 36 | 71 | 70 | 69 | 68 | 67 | 66 | 65 | 427 |
| persistence | 38 | 71 | 70 | 69 | 68 | 67 | 66 | 65 | 427 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
