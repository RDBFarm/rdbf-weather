# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (148 days on file, through 2026-11-28) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.8 | 2.8 | 3.3 | 3.7 | 3.8 | 4.5 | 1.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.4 | 3.7 | 4.1 | 5.1 | 5.0 | 6.0 | 7.8 |
| open-meteo-gfs | 2.7 | 3.5 | 3.6 | 3.8 | 3.6 | 4.9 | 5.9 | 6.5 | 8.2 |
| persistence | 6.1 | 7.8 | 9.1 | 9.9 | 9.6 | 9.4 | 8.7 | 9.4 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.1 | -2.0 | -2.3 | -2.5 | -2.6 | -2.6 | -1.0* | — |
| open-meteo-ecmwf | -2.9 | -2.4 | -2.8 | -3.1 | -3.0 | -3.2 | -3.2 | -3.9 | -4.4 |
| open-meteo-gfs | -2.7 | -3.0 | -2.8 | -3.4 | -2.8 | -4.3 | -4.6 | -5.8 | -5.9 |
| persistence | 2.6 | 1.4 | 1.9 | 2.8 | 3.1 | 3.1 | 3.3 | 3.5 | 4.2 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 8.0* | 3.5 | 3.5 | 3.4 | 3.8 | 4.4 | 5.2 | 5.7 | — |
| open-meteo-ecmwf | 4.6 | 4.9 | 5.1 | 5.1 | 5.1 | 5.2 | 5.7 | 6.4 | 6.9 |
| open-meteo-gfs | 3.3 | 4.2 | 3.9 | 4.8 | 4.9 | 5.2 | 5.6 | 5.8 | 8.4 |
| persistence | 4.9 | 8.1 | 9.5 | 9.4 | 9.0 | 9.0 | 8.6 | 8.9 | 10.2 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.052 | 0.085 | 0.068 | 0.045 | 0.046 | 0.071 | 0.083 | 0.000* | — |
| open-meteo-ecmwf | 0.014 | 0.043 | 0.053 | 0.036 | 0.035 | 0.048 | 0.062 | 0.078 | 0.147 |
| open-meteo-gfs | 0.066 | 0.071 | 0.066 | 0.044 | 0.037 | 0.046 | 0.067 | 0.069 | 0.111 |
| persistence | 0.143 | 0.289 | 0.295 | 0.279 | 0.262 | 0.220 | 0.225 | 0.282 | 0.298 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 90 | 87 | 89 | 91 | 95 | 88 | 88 | 100* | — |
| open-meteo-ecmwf | 100 | 93 | 93 | 95 | 93 | 93 | 90 | 92 | 83 |
| open-meteo-gfs | 85 | 87 | 89 | 93 | 93 | 90 | 92 | 90 | 86 |
| persistence | 86 | 71 | 70 | 72 | 74 | 78 | 78 | 72 | 70 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.03 | 0.03 | 0.07 | 0.10 | 0.13 | 0.12 | 0.04 | 0.15 |
| open-meteo-gfs | 0.01 | 0.02 | 0.02 | 0.08 | 0.07 | 0.08 | 0.14 | 0.20 | 0.14 |
| persistence | 0.02 | 0.10 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 21 | 45 | 44 | 43 | 42 | 41 | 40 | 1 | 0 |
| open-meteo-ecmwf | 20 | 45 | 44 | 43 | 42 | 41 | 40 | 39 | 223 |
| open-meteo-gfs | 20 | 45 | 44 | 43 | 42 | 41 | 40 | 39 | 245 |
| persistence | 21 | 45 | 44 | 43 | 42 | 41 | 40 | 39 | 245 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
