# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (165 days on file, through 2026-12-15) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.6 | 2.8 | 2.8 | 3.1 | 3.2 | 3.4 | 4.0 | 4.0* | — |
| open-meteo-ecmwf | 2.9 | 2.9 | 3.3 | 3.9 | 3.9 | 5.0 | 5.0 | 5.8 | 7.7 |
| open-meteo-gfs | 2.6 | 3.5 | 3.4 | 3.5 | 3.3 | 4.4 | 5.3 | 5.8 | 7.9 |
| persistence | 5.4 | 7.3 | 8.7 | 9.1 | 9.3 | 8.7 | 8.2 | 8.7 | 8.3 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.4 | -1.9 | -1.9 | -2.0 | -2.1 | -2.3 | -2.2 | -4.0* | — |
| open-meteo-ecmwf | -2.7 | -2.3 | -2.8 | -3.2 | -3.1 | -3.7 | -3.7 | -4.0 | -5.0 |
| open-meteo-gfs | -2.3 | -3.0 | -2.5 | -3.0 | -2.6 | -4.0 | -4.1 | -4.7 | -5.9 |
| persistence | 1.7 | 0.8 | 1.1 | 1.6 | 1.9 | 2.1 | 2.4 | 2.8 | 3.4 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.7 | 3.6 | 3.9 | 4.3 | 5.2 | 5.3 | — |
| open-meteo-ecmwf | 4.5 | 4.5 | 4.6 | 4.7 | 4.8 | 5.1 | 5.4 | 6.2 | 7.1 |
| open-meteo-gfs | 3.5 | 4.1 | 4.1 | 4.8 | 5.1 | 5.3 | 5.4 | 6.1 | 8.1 |
| persistence | 5.8 | 9.0 | 9.7 | 9.3 | 9.5 | 9.6 | 8.6 | 8.7 | 9.5 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.047 | 0.106 | 0.076 | 0.088 | 0.081 | 0.117 | 0.133 | 0.154* | — |
| open-meteo-ecmwf | 0.027 | 0.066 | 0.071 | 0.073 | 0.065 | 0.088 | 0.094 | 0.124 | 0.191 |
| open-meteo-gfs | 0.052 | 0.084 | 0.081 | 0.070 | 0.067 | 0.079 | 0.109 | 0.125 | 0.162 |
| persistence | 0.182 | 0.355 | 0.377 | 0.367 | 0.356 | 0.328 | 0.333 | 0.339 | 0.368 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 91 | 84 | 87 | 85 | 90 | 83 | 79 | 67* | — |
| open-meteo-ecmwf | 97 | 90 | 90 | 90 | 88 | 86 | 86 | 86 | 75 |
| open-meteo-gfs | 90 | 85 | 87 | 88 | 88 | 88 | 86 | 80 | 77 |
| persistence | 82 | 65 | 62 | 63 | 64 | 67 | 67 | 66 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.02 | 0.08 | 0.06 | 0.09 | 0.12 | 0.14 | 0.13 | 0.09 | 0.18 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.09 | 0.09 | 0.13 | 0.19 | 0.17 |
| persistence | 0.06 | 0.13 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 33 | 62 | 61 | 60 | 59 | 58 | 57 | 3 | 0 |
| open-meteo-ecmwf | 32 | 62 | 61 | 60 | 59 | 58 | 57 | 56 | 331 |
| open-meteo-gfs | 31 | 62 | 61 | 60 | 59 | 58 | 57 | 56 | 364 |
| persistence | 33 | 62 | 61 | 60 | 59 | 58 | 57 | 56 | 364 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
