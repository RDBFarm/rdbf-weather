# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (166 days on file, through 2026-12-16) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.5 | 2.7 | 2.7 | 3.1 | 3.1 | 3.4 | 3.9 | 4.0* | — |
| open-meteo-ecmwf | 2.8 | 2.9 | 3.3 | 3.8 | 3.8 | 5.0 | 5.0 | 5.7 | 7.7 |
| open-meteo-gfs | 2.5 | 3.4 | 3.4 | 3.5 | 3.4 | 4.4 | 5.3 | 5.8 | 7.9 |
| persistence | 5.8 | 7.4 | 8.8 | 9.1 | 9.2 | 8.6 | 8.3 | 8.7 | 8.5 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.3 | -1.8 | -1.8 | -2.0 | -2.0 | -2.3 | -2.2 | -2.0* | — |
| open-meteo-ecmwf | -2.6 | -2.3 | -2.7 | -3.2 | -3.1 | -3.7 | -3.6 | -3.9 | -4.9 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.9 | -2.6 | -3.9 | -4.1 | -4.7 | -5.6 |
| persistence | 2.2 | 1.1 | 1.3 | 1.8 | 1.9 | 2.2 | 2.6 | 2.9 | 3.7 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.8 | 3.8 | 3.6 | 3.9 | 4.2 | 5.1 | 5.3 | — |
| open-meteo-ecmwf | 4.4 | 4.5 | 4.6 | 4.7 | 4.7 | 5.1 | 5.4 | 6.2 | 7.1 |
| open-meteo-gfs | 3.4 | 4.1 | 4.0 | 4.8 | 5.0 | 5.3 | 5.4 | 6.0 | 8.1 |
| persistence | 6.0 | 9.1 | 9.5 | 9.2 | 9.4 | 9.6 | 8.6 | 8.6 | 9.5 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.049 | 0.104 | 0.075 | 0.087 | 0.080 | 0.115 | 0.131 | 0.127* | — |
| open-meteo-ecmwf | 0.055 | 0.075 | 0.070 | 0.072 | 0.064 | 0.087 | 0.093 | 0.123 | 0.192 |
| open-meteo-gfs | 0.050 | 0.083 | 0.086 | 0.075 | 0.067 | 0.078 | 0.108 | 0.123 | 0.161 |
| persistence | 0.206 | 0.365 | 0.371 | 0.361 | 0.350 | 0.322 | 0.328 | 0.333 | 0.369 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 91 | 84 | 87 | 85 | 90 | 83 | 79 | 75* | — |
| open-meteo-ecmwf | 94 | 89 | 90 | 90 | 88 | 86 | 86 | 86 | 75 |
| open-meteo-gfs | 91 | 86 | 85 | 87 | 88 | 88 | 86 | 81 | 77 |
| persistence | 79 | 63 | 63 | 64 | 65 | 68 | 67 | 67 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.03 | 0.08 | 0.06 | 0.09 | 0.11 | 0.14 | 0.13 | 0.09 | 0.19 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.09 | 0.09 | 0.13 | 0.19 | 0.16 |
| persistence | 0.08 | 0.14 | 0.13 | 0.11 | 0.13 | 0.13 | 0.13 | 0.12 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 34 | 63 | 62 | 61 | 60 | 59 | 58 | 4 | 0 |
| open-meteo-ecmwf | 33 | 63 | 62 | 61 | 60 | 59 | 58 | 57 | 337 |
| open-meteo-gfs | 32 | 63 | 62 | 61 | 60 | 59 | 58 | 57 | 371 |
| persistence | 34 | 63 | 62 | 61 | 60 | 59 | 58 | 57 | 371 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
