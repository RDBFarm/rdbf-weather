# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (172 days on file, through 2026-12-22) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.7 | 3.0 | 3.1 | 3.4 | 4.0 | 3.5* | — |
| open-meteo-ecmwf | 2.6 | 2.8 | 3.3 | 3.7 | 3.8 | 4.9 | 4.9 | 5.6 | 7.7 |
| open-meteo-gfs | 2.6 | 3.4 | 3.3 | 3.3 | 3.2 | 4.3 | 5.2 | 6.0 | 7.8 |
| persistence | 5.9 | 7.5 | 8.9 | 9.3 | 9.4 | 8.6 | 8.0 | 8.3 | 8.6 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.1 | -1.9 | -1.8 | -1.9 | -2.0 | -2.1 | -1.9 | -0.8* | — |
| open-meteo-ecmwf | -2.3 | -2.3 | -2.8 | -3.1 | -3.1 | -3.6 | -3.5 | -3.7 | -4.9 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.8 | -2.5 | -3.8 | -4.2 | -4.8 | -5.7 |
| persistence | 1.8 | 0.9 | 1.2 | 1.9 | 2.1 | 2.4 | 2.9 | 3.1 | 4.1 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.7 | 3.5 | 3.8 | 4.2 | 5.0 | 5.2 | — |
| open-meteo-ecmwf | 4.5 | 4.6 | 4.6 | 4.7 | 4.7 | 5.1 | 5.4 | 6.1 | 6.8 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 4.8 | 5.1 | 5.4 | 5.4 | 5.9 | 7.9 |
| persistence | 5.8 | 8.9 | 9.5 | 9.3 | 9.4 | 9.6 | 8.8 | 8.6 | 9.7 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.096 | 0.069 | 0.080 | 0.074 | 0.108 | 0.120 | 0.086* | — |
| open-meteo-ecmwf | 0.049 | 0.069 | 0.065 | 0.066 | 0.059 | 0.079 | 0.085 | 0.112 | 0.176 |
| open-meteo-gfs | 0.044 | 0.075 | 0.079 | 0.069 | 0.061 | 0.071 | 0.098 | 0.112 | 0.148 |
| persistence | 0.184 | 0.348 | 0.368 | 0.358 | 0.348 | 0.323 | 0.328 | 0.317 | 0.361 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 86 | 88 | 87 | 91 | 85 | 81 | 83* | — |
| open-meteo-ecmwf | 95 | 90 | 91 | 91 | 89 | 88 | 88 | 87 | 77 |
| open-meteo-gfs | 92 | 87 | 87 | 88 | 89 | 89 | 88 | 83 | 80 |
| persistence | 82 | 65 | 63 | 64 | 65 | 68 | 67 | 68 | 64 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.07 | 0.06 | 0.08 | 0.10 | 0.12 | 0.12 | 0.08 | 0.18 |
| open-meteo-gfs | 0.02 | 0.03 | 0.04 | 0.07 | 0.08 | 0.08 | 0.12 | 0.17 | 0.16 |
| persistence | 0.07 | 0.13 | 0.14 | 0.13 | 0.14 | 0.14 | 0.14 | 0.12 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 38 | 69 | 68 | 67 | 66 | 65 | 64 | 6 | 0 |
| open-meteo-ecmwf | 37 | 69 | 68 | 67 | 66 | 65 | 64 | 63 | 375 |
| open-meteo-gfs | 36 | 69 | 68 | 67 | 66 | 65 | 64 | 63 | 413 |
| persistence | 38 | 69 | 68 | 67 | 66 | 65 | 64 | 63 | 413 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
