# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (164 days on file, through 2026-12-14) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.7 | 2.8 | 2.8 | 3.1 | 3.2 | 3.3 | 3.9 | 4.0* | — |
| open-meteo-ecmwf | 2.9 | 2.9 | 3.4 | 3.9 | 3.9 | 5.1 | 5.0 | 5.8 | 7.7 |
| open-meteo-gfs | 2.6 | 3.5 | 3.5 | 3.6 | 3.4 | 4.5 | 5.3 | 5.9 | 7.9 |
| persistence | 5.5 | 7.3 | 8.7 | 9.1 | 9.2 | 8.7 | 8.2 | 8.8 | 8.4 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.5 | -1.9 | -1.9 | -2.0 | -2.0 | -2.2 | -2.2 | -4.0* | — |
| open-meteo-ecmwf | -2.7 | -2.4 | -2.8 | -3.3 | -3.2 | -3.7 | -3.7 | -4.0 | -4.9 |
| open-meteo-gfs | -2.3 | -3.0 | -2.6 | -3.0 | -2.6 | -4.0 | -4.1 | -4.7 | -5.8 |
| persistence | 1.8 | 0.9 | 1.3 | 1.9 | 2.1 | 2.3 | 2.6 | 2.8 | 3.5 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 3.4* | 3.6 | 3.5 | 3.5 | 3.9 | 4.4 | 5.2 | 5.4 | — |
| open-meteo-ecmwf | 4.5 | 4.6 | 4.6 | 4.7 | 4.8 | 5.0 | 5.5 | 6.2 | 7.1 |
| open-meteo-gfs | 3.6 | 4.2 | 4.1 | 4.9 | 5.1 | 5.3 | 5.4 | 6.1 | 8.2 |
| persistence | 5.8 | 9.0 | 9.6 | 9.4 | 9.6 | 9.5 | 8.5 | 8.8 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.048 | 0.107 | 0.077 | 0.086 | 0.078 | 0.108 | 0.127 | 0.154* | — |
| open-meteo-ecmwf | 0.028 | 0.058 | 0.068 | 0.066 | 0.061 | 0.078 | 0.093 | 0.120 | 0.187 |
| open-meteo-gfs | 0.052 | 0.085 | 0.081 | 0.065 | 0.062 | 0.076 | 0.108 | 0.120 | 0.155 |
| persistence | 0.188 | 0.344 | 0.367 | 0.356 | 0.345 | 0.316 | 0.321 | 0.327 | 0.367 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 91 | 84 | 87 | 85 | 91 | 84 | 80 | 67* | — |
| open-meteo-ecmwf | 97 | 92 | 92 | 92 | 90 | 88 | 86 | 87 | 76 |
| open-meteo-gfs | 90 | 85 | 87 | 90 | 90 | 88 | 86 | 82 | 78 |
| persistence | 81 | 66 | 63 | 64 | 66 | 68 | 68 | 67 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.07 | 0.06 | 0.09 | 0.11 | 0.13 | 0.13 | 0.08 | 0.18 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.08 | 0.08 | 0.12 | 0.18 | 0.16 |
| persistence | 0.06 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.13 | 0.11 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 32 | 61 | 60 | 59 | 58 | 57 | 56 | 3 | 0 |
| open-meteo-ecmwf | 31 | 61 | 60 | 59 | 58 | 57 | 56 | 55 | 325 |
| open-meteo-gfs | 30 | 61 | 60 | 59 | 58 | 57 | 56 | 55 | 357 |
| persistence | 32 | 61 | 60 | 59 | 58 | 57 | 56 | 55 | 357 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
