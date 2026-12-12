# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (161 days on file, through 2026-12-11) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.7 | 2.8 | 2.8 | 3.1 | 3.3 | 3.4 | 4.1 | 5.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.4 | 3.9 | 4.0 | 5.2 | 5.0 | 5.8 | 7.8 |
| open-meteo-gfs | 2.8 | 3.6 | 3.5 | 3.6 | 3.4 | 4.6 | 5.4 | 6.1 | 8.1 |
| persistence | 5.8 | 7.4 | 8.9 | 9.4 | 9.3 | 8.8 | 8.2 | 8.9 | 8.6 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.7 | -2.0 | -2.0 | -2.1 | -2.1 | -2.4 | -2.3 | -5.0* | — |
| open-meteo-ecmwf | -2.8 | -2.5 | -2.9 | -3.4 | -3.2 | -3.7 | -3.6 | -3.9 | -4.9 |
| open-meteo-gfs | -2.5 | -3.1 | -2.7 | -3.2 | -2.6 | -4.1 | -4.2 | -5.0 | -6.0 |
| persistence | 2.3 | 1.2 | 1.6 | 2.1 | 2.1 | 2.3 | 2.3 | 2.6 | 3.6 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 3.6* | 3.6 | 3.5 | 3.5 | 3.9 | 4.4 | 5.2 | 5.4 | — |
| open-meteo-ecmwf | 4.5 | 4.6 | 4.6 | 4.8 | 4.8 | 5.0 | 5.5 | 6.3 | 7.0 |
| open-meteo-gfs | 3.5 | 4.2 | 4.1 | 4.9 | 5.2 | 5.3 | 5.5 | 6.1 | 8.3 |
| persistence | 5.3 | 8.7 | 9.8 | 9.6 | 9.4 | 9.1 | 8.1 | 8.7 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.043 | 0.106 | 0.074 | 0.079 | 0.077 | 0.106 | 0.124 | 0.186* | — |
| open-meteo-ecmwf | 0.031 | 0.060 | 0.071 | 0.068 | 0.064 | 0.081 | 0.095 | 0.125 | 0.183 |
| open-meteo-gfs | 0.057 | 0.087 | 0.083 | 0.069 | 0.065 | 0.079 | 0.109 | 0.123 | 0.152 |
| persistence | 0.172 | 0.345 | 0.368 | 0.357 | 0.345 | 0.296 | 0.283 | 0.308 | 0.363 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 93 | 84 | 88 | 86 | 93 | 85 | 81 | 50* | — |
| open-meteo-ecmwf | 96 | 91 | 91 | 91 | 89 | 87 | 85 | 87 | 77 |
| open-meteo-gfs | 89 | 84 | 86 | 89 | 89 | 87 | 85 | 81 | 79 |
| persistence | 83 | 66 | 63 | 64 | 65 | 70 | 72 | 69 | 64 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.07 | 0.05 | 0.09 | 0.11 | 0.13 | 0.13 | 0.08 | 0.17 |
| open-meteo-gfs | 0.01 | 0.04 | 0.03 | 0.08 | 0.07 | 0.08 | 0.13 | 0.19 | 0.15 |
| persistence | 0.03 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.11 | 0.10 | 0.12 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 29 | 58 | 57 | 56 | 55 | 54 | 53 | 2 | 0 |
| open-meteo-ecmwf | 28 | 58 | 57 | 56 | 55 | 54 | 53 | 52 | 306 |
| open-meteo-gfs | 27 | 58 | 57 | 56 | 55 | 54 | 53 | 52 | 336 |
| persistence | 29 | 58 | 57 | 56 | 55 | 54 | 53 | 52 | 336 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
