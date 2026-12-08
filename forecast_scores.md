# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (157 days on file, through 2026-12-07) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.9 | 2.9 | 2.8 | 3.2 | 3.4 | 3.6 | 4.3 | 5.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.5 | 4.0 | 4.1 | 5.2 | 5.1 | 6.1 | 8.1 |
| open-meteo-gfs | 2.9 | 3.6 | 3.6 | 3.7 | 3.5 | 4.6 | 5.4 | 6.3 | 8.2 |
| persistence | 6.0 | 7.6 | 8.8 | 9.2 | 9.3 | 8.7 | 8.3 | 9.1 | 8.9 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.8 | -2.0 | -2.0 | -2.1 | -2.2 | -2.4 | -2.5 | -5.0* | — |
| open-meteo-ecmwf | -3.0 | -2.5 | -2.9 | -3.5 | -3.3 | -3.6 | -3.7 | -4.3 | -5.3 |
| open-meteo-gfs | -2.8 | -3.2 | -2.8 | -3.2 | -2.7 | -4.0 | -4.1 | -5.1 | -6.2 |
| persistence | 2.1 | 0.9 | 1.0 | 1.5 | 1.5 | 1.7 | 2.1 | 2.4 | 3.7 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 5.0* | 3.7 | 3.6 | 3.5 | 3.8 | 4.3 | 5.2 | 5.5 | — |
| open-meteo-ecmwf | 4.6 | 4.6 | 4.6 | 4.9 | 4.9 | 5.1 | 5.7 | 6.4 | 7.1 |
| open-meteo-gfs | 3.4 | 4.2 | 4.1 | 4.9 | 5.1 | 5.2 | 5.5 | 6.4 | 8.3 |
| persistence | 5.2 | 8.4 | 9.4 | 9.4 | 9.4 | 9.4 | 8.6 | 8.8 | 9.8 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.044 | 0.105 | 0.066 | 0.073 | 0.076 | 0.107 | 0.125 | 0.186* | — |
| open-meteo-ecmwf | 0.012 | 0.058 | 0.067 | 0.055 | 0.059 | 0.085 | 0.100 | 0.130 | 0.184 |
| open-meteo-gfs | 0.063 | 0.083 | 0.074 | 0.060 | 0.062 | 0.082 | 0.114 | 0.129 | 0.160 |
| persistence | 0.200 | 0.352 | 0.358 | 0.327 | 0.314 | 0.280 | 0.286 | 0.312 | 0.347 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 89 | 88 | 92 | 84 | 82 | 50* | — |
| open-meteo-ecmwf | 100 | 93 | 92 | 94 | 90 | 86 | 84 | 85 | 76 |
| open-meteo-gfs | 88 | 85 | 89 | 92 | 90 | 86 | 84 | 79 | 77 |
| persistence | 80 | 65 | 64 | 67 | 69 | 72 | 71 | 69 | 65 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.07 | 0.05 | 0.10 | 0.11 | 0.13 | 0.14 | 0.06 | 0.16 |
| open-meteo-gfs | 0.01 | 0.04 | 0.04 | 0.09 | 0.08 | 0.08 | 0.14 | 0.20 | 0.15 |
| persistence | 0.04 | 0.11 | 0.11 | 0.09 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 25 | 54 | 53 | 52 | 51 | 50 | 49 | 2 | 0 |
| open-meteo-ecmwf | 24 | 54 | 53 | 52 | 51 | 50 | 49 | 48 | 281 |
| open-meteo-gfs | 24 | 54 | 53 | 52 | 51 | 50 | 49 | 48 | 308 |
| persistence | 25 | 54 | 53 | 52 | 51 | 50 | 49 | 48 | 308 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
