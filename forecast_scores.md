# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (154 days on file, through 2026-12-04) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.9 | 3.2 | 3.5 | 3.6 | 4.2 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 3.0 | 3.6 | 3.9 | 4.0 | 5.1 | 4.9 | 5.9 | 7.7 |
| open-meteo-gfs | 2.9 | 3.6 | 3.7 | 3.8 | 3.6 | 4.7 | 5.6 | 6.5 | 8.1 |
| persistence | 6.0 | 7.8 | 8.9 | 9.3 | 9.2 | 8.8 | 8.4 | 9.3 | 8.9 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.3 | -2.2 | -2.4 | -2.4 | -2.4 | -2.3 | -1.0* | — |
| open-meteo-ecmwf | -3.0 | -2.6 | -3.0 | -3.4 | -3.1 | -3.4 | -3.3 | -3.9 | -4.6 |
| open-meteo-gfs | -2.8 | -3.1 | -3.0 | -3.5 | -3.0 | -4.2 | -4.3 | -5.2 | -5.9 |
| persistence | 2.1 | 1.0 | 1.4 | 2.1 | 2.2 | 2.2 | 2.5 | 3.0 | 4.4 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 5.0* | 3.5 | 3.4 | 3.3 | 3.7 | 4.3 | 5.2 | 5.6 | — |
| open-meteo-ecmwf | 4.6 | 4.8 | 4.9 | 4.9 | 5.0 | 5.0 | 5.5 | 6.2 | 6.8 |
| open-meteo-gfs | 3.4 | 4.3 | 4.2 | 5.1 | 5.3 | 5.4 | 5.8 | 6.4 | 8.4 |
| persistence | 5.2 | 8.1 | 9.1 | 9.0 | 9.1 | 9.2 | 8.4 | 8.7 | 9.8 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.093 | 0.061 | 0.045 | 0.045 | 0.083 | 0.111 | 0.000* | — |
| open-meteo-ecmwf | 0.012 | 0.042 | 0.050 | 0.035 | 0.035 | 0.059 | 0.088 | 0.103 | 0.165 |
| open-meteo-gfs | 0.063 | 0.068 | 0.059 | 0.044 | 0.045 | 0.066 | 0.097 | 0.105 | 0.141 |
| persistence | 0.200 | 0.333 | 0.320 | 0.306 | 0.312 | 0.298 | 0.261 | 0.289 | 0.328 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 86 | 90 | 92 | 96 | 87 | 85 | 100* | — |
| open-meteo-ecmwf | 100 | 94 | 94 | 96 | 94 | 91 | 87 | 89 | 79 |
| open-meteo-gfs | 88 | 86 | 90 | 94 | 92 | 87 | 87 | 84 | 80 |
| persistence | 80 | 67 | 68 | 69 | 69 | 70 | 74 | 71 | 67 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.04 | 0.03 | 0.07 | 0.10 | 0.12 | 0.12 | 0.04 | 0.16 |
| open-meteo-gfs | 0.01 | 0.03 | 0.03 | 0.08 | 0.07 | 0.07 | 0.13 | 0.19 | 0.14 |
| persistence | 0.04 | 0.11 | 0.11 | 0.09 | 0.10 | 0.11 | 0.11 | 0.10 | 0.08 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 25 | 51 | 50 | 49 | 48 | 47 | 46 | 1 | 0 |
| open-meteo-ecmwf | 24 | 51 | 50 | 49 | 48 | 47 | 46 | 45 | 260 |
| open-meteo-gfs | 24 | 51 | 50 | 49 | 48 | 47 | 46 | 45 | 287 |
| persistence | 25 | 51 | 50 | 49 | 48 | 47 | 46 | 45 | 287 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
