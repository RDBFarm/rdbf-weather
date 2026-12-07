# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (156 days on file, through 2026-12-06) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.8 | 3.1 | 3.4 | 3.6 | 4.3 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.5 | 4.0 | 4.1 | 5.2 | 5.1 | 6.1 | 8.0 |
| open-meteo-gfs | 2.9 | 3.6 | 3.6 | 3.7 | 3.6 | 4.6 | 5.4 | 6.4 | 8.1 |
| persistence | 6.0 | 7.6 | 8.9 | 9.4 | 9.3 | 8.6 | 8.4 | 9.3 | 8.9 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.1 | -2.1 | -2.3 | -2.3 | -2.5 | -2.4 | -1.0* | — |
| open-meteo-ecmwf | -3.0 | -2.5 | -3.0 | -3.5 | -3.2 | -3.6 | -3.6 | -4.3 | -5.1 |
| open-meteo-gfs | -2.8 | -3.2 | -2.8 | -3.3 | -2.8 | -4.1 | -4.1 | -5.2 | -6.0 |
| persistence | 2.1 | 0.8 | 1.1 | 1.5 | 1.7 | 2.0 | 2.3 | 2.5 | 3.9 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 5.0* | 3.5 | 3.3 | 3.3 | 3.7 | 4.2 | 5.2 | 5.7 | — |
| open-meteo-ecmwf | 4.6 | 4.7 | 4.7 | 5.0 | 5.0 | 5.1 | 5.7 | 6.5 | 7.1 |
| open-meteo-gfs | 3.4 | 4.1 | 4.1 | 5.0 | 5.2 | 5.2 | 5.6 | 6.5 | 8.4 |
| persistence | 5.2 | 8.4 | 9.5 | 9.5 | 9.3 | 9.3 | 8.8 | 8.8 | 9.9 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.107 | 0.066 | 0.059 | 0.060 | 0.090 | 0.117 | 0.000* | — |
| open-meteo-ecmwf | 0.012 | 0.040 | 0.049 | 0.037 | 0.040 | 0.068 | 0.090 | 0.121 | 0.183 |
| open-meteo-gfs | 0.063 | 0.067 | 0.056 | 0.043 | 0.045 | 0.068 | 0.104 | 0.123 | 0.161 |
| persistence | 0.200 | 0.340 | 0.346 | 0.333 | 0.320 | 0.286 | 0.271 | 0.298 | 0.349 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 88 | 90 | 94 | 86 | 83 | 100* | — |
| open-meteo-ecmwf | 100 | 94 | 94 | 96 | 92 | 88 | 85 | 87 | 75 |
| open-meteo-gfs | 88 | 87 | 90 | 94 | 92 | 88 | 85 | 81 | 77 |
| persistence | 80 | 66 | 65 | 67 | 68 | 71 | 73 | 70 | 65 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.06 | 0.04 | 0.08 | 0.11 | 0.13 | 0.13 | 0.05 | 0.16 |
| open-meteo-gfs | 0.01 | 0.04 | 0.03 | 0.08 | 0.07 | 0.08 | 0.14 | 0.19 | 0.15 |
| persistence | 0.04 | 0.11 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.09 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 25 | 53 | 52 | 51 | 50 | 49 | 48 | 1 | 0 |
| open-meteo-ecmwf | 24 | 53 | 52 | 51 | 50 | 49 | 48 | 47 | 274 |
| open-meteo-gfs | 24 | 53 | 52 | 51 | 50 | 49 | 48 | 47 | 301 |
| persistence | 25 | 53 | 52 | 51 | 50 | 49 | 48 | 47 | 301 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
