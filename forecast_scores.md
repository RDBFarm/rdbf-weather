# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (160 days on file, through 2026-12-10) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.8 | 2.8 | 2.8 | 3.2 | 3.3 | 3.5 | 4.1 | 5.0* | — |
| open-meteo-ecmwf | 3.1 | 2.9 | 3.4 | 3.9 | 4.0 | 5.2 | 5.0 | 5.9 | 7.9 |
| open-meteo-gfs | 2.8 | 3.6 | 3.6 | 3.6 | 3.5 | 4.6 | 5.4 | 6.1 | 8.1 |
| persistence | 6.0 | 7.5 | 9.0 | 9.3 | 9.4 | 8.6 | 8.2 | 8.9 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.7 | -2.0 | -2.0 | -2.1 | -2.1 | -2.4 | -2.4 | -5.0* | — |
| open-meteo-ecmwf | -2.8 | -2.5 | -2.9 | -3.4 | -3.2 | -3.7 | -3.7 | -4.0 | -5.0 |
| open-meteo-gfs | -2.5 | -3.1 | -2.7 | -3.2 | -2.7 | -4.1 | -4.2 | -4.9 | -6.0 |
| persistence | 2.4 | 1.2 | 1.6 | 1.9 | 2.0 | 1.9 | 2.2 | 2.4 | 3.6 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 3.6* | 3.6 | 3.6 | 3.5 | 3.9 | 4.4 | 5.3 | 5.5 | — |
| open-meteo-ecmwf | 4.6 | 4.6 | 4.6 | 4.8 | 4.8 | 5.1 | 5.6 | 6.3 | 7.1 |
| open-meteo-gfs | 3.5 | 4.2 | 4.1 | 5.0 | 5.2 | 5.3 | 5.6 | 6.3 | 8.4 |
| persistence | 5.5 | 8.7 | 9.8 | 9.7 | 9.4 | 9.0 | 8.2 | 8.8 | 9.7 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.107 | 0.074 | 0.075 | 0.075 | 0.105 | 0.126 | 0.186* | — |
| open-meteo-ecmwf | 0.015 | 0.060 | 0.068 | 0.060 | 0.056 | 0.082 | 0.097 | 0.127 | 0.182 |
| open-meteo-gfs | 0.057 | 0.085 | 0.078 | 0.062 | 0.061 | 0.079 | 0.111 | 0.125 | 0.154 |
| persistence | 0.179 | 0.351 | 0.375 | 0.364 | 0.333 | 0.283 | 0.269 | 0.314 | 0.359 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 93 | 84 | 88 | 87 | 93 | 85 | 81 | 50* | — |
| open-meteo-ecmwf | 100 | 91 | 91 | 93 | 91 | 87 | 85 | 86 | 77 |
| open-meteo-gfs | 89 | 84 | 88 | 91 | 91 | 87 | 85 | 80 | 79 |
| persistence | 82 | 65 | 62 | 64 | 67 | 72 | 73 | 69 | 64 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.06 | 0.05 | 0.09 | 0.11 | 0.13 | 0.13 | 0.08 | 0.17 |
| open-meteo-gfs | 0.01 | 0.04 | 0.03 | 0.08 | 0.08 | 0.08 | 0.13 | 0.19 | 0.15 |
| persistence | 0.03 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 28 | 57 | 56 | 55 | 54 | 53 | 52 | 2 | 0 |
| open-meteo-ecmwf | 27 | 57 | 56 | 55 | 54 | 53 | 52 | 51 | 300 |
| open-meteo-gfs | 27 | 57 | 56 | 55 | 54 | 53 | 52 | 51 | 329 |
| persistence | 28 | 57 | 56 | 55 | 54 | 53 | 52 | 51 | 329 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
