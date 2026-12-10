# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (159 days on file, through 2026-12-09) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.8 | 2.8 | 3.2 | 3.4 | 3.5 | 4.2 | 5.0* | — |
| open-meteo-ecmwf | 3.1 | 2.9 | 3.5 | 4.0 | 4.1 | 5.2 | 5.1 | 5.9 | 8.0 |
| open-meteo-gfs | 2.8 | 3.6 | 3.6 | 3.6 | 3.5 | 4.5 | 5.5 | 6.2 | 8.2 |
| persistence | 6.0 | 7.6 | 8.9 | 9.3 | 9.2 | 8.6 | 8.1 | 8.9 | 8.7 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.1 | -2.1 | -2.2 | -2.2 | -2.5 | -2.5 | -5.0* | — |
| open-meteo-ecmwf | -3.0 | -2.6 | -2.9 | -3.5 | -3.2 | -3.7 | -3.7 | -4.2 | -5.1 |
| open-meteo-gfs | -2.7 | -3.2 | -2.8 | -3.2 | -2.7 | -4.0 | -4.2 | -5.0 | -6.1 |
| persistence | 2.3 | 1.2 | 1.4 | 1.8 | 1.7 | 1.8 | 2.0 | 2.3 | 3.6 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.0* | 3.6 | 3.6 | 3.5 | 3.9 | 4.5 | 5.4 | 5.6 | — |
| open-meteo-ecmwf | 4.7 | 4.7 | 4.7 | 4.9 | 4.9 | 5.1 | 5.6 | 6.4 | 7.2 |
| open-meteo-gfs | 3.6 | 4.2 | 4.2 | 5.0 | 5.3 | 5.4 | 5.6 | 6.4 | 8.5 |
| persistence | 5.3 | 8.7 | 9.9 | 9.7 | 9.3 | 9.2 | 8.3 | 8.8 | 9.8 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.041 | 0.102 | 0.064 | 0.071 | 0.074 | 0.105 | 0.122 | 0.186* | — |
| open-meteo-ecmwf | 0.011 | 0.056 | 0.064 | 0.053 | 0.057 | 0.082 | 0.097 | 0.125 | 0.182 |
| open-meteo-gfs | 0.058 | 0.080 | 0.071 | 0.058 | 0.060 | 0.080 | 0.110 | 0.124 | 0.157 |
| persistence | 0.185 | 0.357 | 0.382 | 0.352 | 0.321 | 0.269 | 0.275 | 0.320 | 0.354 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 93 | 86 | 89 | 89 | 92 | 85 | 82 | 50* | — |
| open-meteo-ecmwf | 100 | 93 | 93 | 94 | 91 | 87 | 84 | 86 | 76 |
| open-meteo-gfs | 88 | 86 | 89 | 93 | 91 | 87 | 84 | 80 | 78 |
| persistence | 81 | 64 | 62 | 65 | 68 | 73 | 73 | 68 | 65 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.07 | 0.05 | 0.09 | 0.11 | 0.13 | 0.13 | 0.06 | 0.17 |
| open-meteo-gfs | 0.01 | 0.04 | 0.03 | 0.08 | 0.08 | 0.08 | 0.13 | 0.19 | 0.15 |
| persistence | 0.03 | 0.11 | 0.12 | 0.09 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 27 | 56 | 55 | 54 | 53 | 52 | 51 | 2 | 0 |
| open-meteo-ecmwf | 26 | 56 | 55 | 54 | 53 | 52 | 51 | 50 | 294 |
| open-meteo-gfs | 26 | 56 | 55 | 54 | 53 | 52 | 51 | 50 | 322 |
| persistence | 27 | 56 | 55 | 54 | 53 | 52 | 51 | 50 | 322 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
