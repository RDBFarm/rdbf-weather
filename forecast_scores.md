# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (158 days on file, through 2026-12-08) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.8 | 3.2 | 3.4 | 3.5 | 4.2 | 5.0* | — |
| open-meteo-ecmwf | 3.1 | 2.9 | 3.5 | 4.0 | 4.1 | 5.3 | 5.1 | 6.0 | 8.0 |
| open-meteo-gfs | 2.9 | 3.6 | 3.6 | 3.6 | 3.5 | 4.6 | 5.4 | 6.2 | 8.2 |
| persistence | 6.2 | 7.5 | 9.0 | 9.2 | 9.2 | 8.6 | 8.2 | 9.0 | 8.8 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.1 | -2.1 | -2.2 | -2.2 | -2.5 | -2.5 | -5.0* | — |
| open-meteo-ecmwf | -3.0 | -2.5 | -2.9 | -3.5 | -3.2 | -3.7 | -3.6 | -4.2 | -5.2 |
| open-meteo-gfs | -2.8 | -3.2 | -2.8 | -3.2 | -2.6 | -4.1 | -4.1 | -5.1 | -6.1 |
| persistence | 2.5 | 1.0 | 1.3 | 1.5 | 1.6 | 1.7 | 2.0 | 2.5 | 3.6 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.4* | 3.7 | 3.6 | 3.5 | 3.9 | 4.5 | 5.4 | 5.5 | — |
| open-meteo-ecmwf | 4.7 | 4.6 | 4.7 | 4.9 | 4.9 | 5.1 | 5.7 | 6.4 | 7.1 |
| open-meteo-gfs | 3.5 | 4.2 | 4.1 | 4.9 | 5.2 | 5.2 | 5.5 | 6.4 | 8.3 |
| persistence | 5.5 | 8.6 | 9.6 | 9.4 | 9.3 | 9.2 | 8.5 | 8.9 | 9.8 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.042 | 0.103 | 0.065 | 0.072 | 0.075 | 0.105 | 0.123 | 0.186* | — |
| open-meteo-ecmwf | 0.011 | 0.057 | 0.065 | 0.054 | 0.058 | 0.083 | 0.099 | 0.128 | 0.181 |
| open-meteo-gfs | 0.061 | 0.081 | 0.073 | 0.059 | 0.061 | 0.080 | 0.112 | 0.126 | 0.158 |
| persistence | 0.192 | 0.364 | 0.370 | 0.340 | 0.308 | 0.275 | 0.280 | 0.327 | 0.349 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 89 | 89 | 92 | 84 | 82 | 50* | — |
| open-meteo-ecmwf | 100 | 93 | 93 | 94 | 90 | 86 | 84 | 86 | 76 |
| open-meteo-gfs | 88 | 85 | 89 | 92 | 90 | 86 | 84 | 80 | 78 |
| persistence | 81 | 64 | 63 | 66 | 69 | 73 | 72 | 67 | 65 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.07 | 0.05 | 0.09 | 0.11 | 0.13 | 0.13 | 0.06 | 0.16 |
| open-meteo-gfs | 0.01 | 0.04 | 0.03 | 0.08 | 0.08 | 0.08 | 0.14 | 0.19 | 0.15 |
| persistence | 0.03 | 0.12 | 0.11 | 0.10 | 0.11 | 0.10 | 0.11 | 0.11 | 0.10 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 26 | 55 | 54 | 53 | 52 | 51 | 50 | 2 | 0 |
| open-meteo-ecmwf | 25 | 55 | 54 | 53 | 52 | 51 | 50 | 49 | 288 |
| open-meteo-gfs | 25 | 55 | 54 | 53 | 52 | 51 | 50 | 49 | 315 |
| persistence | 26 | 55 | 54 | 53 | 52 | 51 | 50 | 49 | 315 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
