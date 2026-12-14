# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (162 days on file, through 2026-12-12) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.8 | 2.8 | 2.8 | 3.1 | 3.2 | 3.4 | 4.0 | 5.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.4 | 3.9 | 4.0 | 5.2 | 5.0 | 5.8 | 7.7 |
| open-meteo-gfs | 2.8 | 3.5 | 3.5 | 3.6 | 3.4 | 4.6 | 5.4 | 6.0 | 8.0 |
| persistence | 5.6 | 7.4 | 8.8 | 9.2 | 9.4 | 8.7 | 8.4 | 8.9 | 8.5 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.7 | -2.0 | -2.0 | -2.1 | -2.1 | -2.3 | -2.2 | -5.0* | — |
| open-meteo-ecmwf | -2.8 | -2.5 | -2.9 | -3.4 | -3.2 | -3.7 | -3.6 | -3.9 | -4.9 |
| open-meteo-gfs | -2.5 | -3.1 | -2.7 | -3.2 | -2.7 | -4.1 | -4.2 | -4.9 | -6.0 |
| persistence | 2.2 | 1.2 | 1.6 | 2.1 | 2.3 | 2.3 | 2.6 | 2.7 | 3.6 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 3.6* | 3.6 | 3.5 | 3.5 | 3.9 | 4.4 | 5.2 | 5.4 | — |
| open-meteo-ecmwf | 4.5 | 4.6 | 4.6 | 4.8 | 4.8 | 5.1 | 5.6 | 6.3 | 7.0 |
| open-meteo-gfs | 3.6 | 4.2 | 4.1 | 4.9 | 5.2 | 5.3 | 5.5 | 6.2 | 8.3 |
| persistence | 5.5 | 8.8 | 9.6 | 9.5 | 9.5 | 9.3 | 8.4 | 8.8 | 9.6 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.041 | 0.104 | 0.072 | 0.078 | 0.076 | 0.104 | 0.122 | 0.186* | — |
| open-meteo-ecmwf | 0.030 | 0.059 | 0.069 | 0.067 | 0.062 | 0.080 | 0.094 | 0.123 | 0.179 |
| open-meteo-gfs | 0.055 | 0.086 | 0.082 | 0.067 | 0.064 | 0.077 | 0.107 | 0.121 | 0.150 |
| persistence | 0.167 | 0.339 | 0.362 | 0.351 | 0.339 | 0.309 | 0.296 | 0.321 | 0.364 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 93 | 85 | 88 | 86 | 93 | 85 | 81 | 50* | — |
| open-meteo-ecmwf | 97 | 92 | 91 | 91 | 89 | 87 | 85 | 87 | 77 |
| open-meteo-gfs | 89 | 85 | 86 | 89 | 89 | 87 | 85 | 81 | 80 |
| persistence | 83 | 66 | 64 | 65 | 66 | 69 | 70 | 68 | 64 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.06 | 0.05 | 0.09 | 0.11 | 0.13 | 0.12 | 0.07 | 0.16 |
| open-meteo-gfs | 0.01 | 0.03 | 0.03 | 0.08 | 0.07 | 0.08 | 0.13 | 0.19 | 0.15 |
| persistence | 0.03 | 0.11 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 30 | 59 | 58 | 57 | 56 | 55 | 54 | 2 | 0 |
| open-meteo-ecmwf | 29 | 59 | 58 | 57 | 56 | 55 | 54 | 53 | 312 |
| open-meteo-gfs | 28 | 59 | 58 | 57 | 56 | 55 | 54 | 53 | 343 |
| persistence | 30 | 59 | 58 | 57 | 56 | 55 | 54 | 53 | 343 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
