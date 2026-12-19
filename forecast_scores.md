# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (168 days on file, through 2026-12-18) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.4 | 2.7 | 2.7 | 3.0 | 3.1 | 3.4 | 3.9 | 4.0* | — |
| open-meteo-ecmwf | 2.7 | 2.8 | 3.3 | 3.8 | 3.8 | 5.0 | 4.9 | 5.7 | 7.7 |
| open-meteo-gfs | 2.6 | 3.4 | 3.3 | 3.4 | 3.3 | 4.3 | 5.2 | 5.8 | 7.8 |
| persistence | 5.7 | 7.6 | 9.0 | 9.2 | 9.2 | 8.5 | 8.1 | 8.6 | 8.6 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.2 | -1.8 | -1.8 | -1.9 | -2.0 | -2.2 | -2.1 | -0.8* | — |
| open-meteo-ecmwf | -2.5 | -2.2 | -2.7 | -3.1 | -3.1 | -3.7 | -3.6 | -3.8 | -4.9 |
| open-meteo-gfs | -2.3 | -2.9 | -2.5 | -2.9 | -2.6 | -3.9 | -4.1 | -4.7 | -5.6 |
| persistence | 1.9 | 1.2 | 1.7 | 2.0 | 2.1 | 2.3 | 2.6 | 3.0 | 4.0 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 4.6 | 3.7 | 3.7 | 3.5 | 3.8 | 4.2 | 5.1 | 5.3 | — |
| open-meteo-ecmwf | 4.4 | 4.5 | 4.6 | 4.7 | 4.7 | 5.0 | 5.3 | 6.1 | 7.0 |
| open-meteo-gfs | 3.4 | 4.2 | 4.0 | 4.8 | 5.0 | 5.2 | 5.3 | 6.0 | 8.0 |
| persistence | 5.9 | 9.2 | 9.9 | 9.4 | 9.2 | 9.5 | 8.7 | 8.5 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.046 | 0.101 | 0.073 | 0.085 | 0.078 | 0.112 | 0.128 | 0.103* | — |
| open-meteo-ecmwf | 0.051 | 0.073 | 0.069 | 0.071 | 0.063 | 0.084 | 0.090 | 0.119 | 0.186 |
| open-meteo-gfs | 0.047 | 0.080 | 0.084 | 0.073 | 0.065 | 0.076 | 0.104 | 0.119 | 0.156 |
| persistence | 0.194 | 0.369 | 0.391 | 0.365 | 0.339 | 0.311 | 0.317 | 0.322 | 0.371 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 92 | 85 | 88 | 86 | 90 | 84 | 80 | 80* | — |
| open-meteo-ecmwf | 94 | 89 | 91 | 90 | 89 | 87 | 87 | 86 | 76 |
| open-meteo-gfs | 91 | 86 | 86 | 87 | 89 | 89 | 87 | 81 | 78 |
| persistence | 81 | 63 | 61 | 63 | 66 | 69 | 68 | 68 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.03 | 0.08 | 0.06 | 0.09 | 0.11 | 0.13 | 0.12 | 0.08 | 0.19 |
| open-meteo-gfs | 0.02 | 0.04 | 0.04 | 0.08 | 0.08 | 0.08 | 0.12 | 0.18 | 0.16 |
| persistence | 0.07 | 0.14 | 0.15 | 0.12 | 0.12 | 0.12 | 0.13 | 0.11 | 0.13 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 36 | 65 | 64 | 63 | 62 | 61 | 60 | 5 | 0 |
| open-meteo-ecmwf | 35 | 65 | 64 | 63 | 62 | 61 | 60 | 59 | 349 |
| open-meteo-gfs | 34 | 65 | 64 | 63 | 62 | 61 | 60 | 59 | 385 |
| persistence | 36 | 65 | 64 | 63 | 62 | 61 | 60 | 59 | 385 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
