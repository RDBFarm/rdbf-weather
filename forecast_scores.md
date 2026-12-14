# RDBF forecast scorecard

_Actuals from station KMDPOOLE58 (163 days on file, through 2026-12-13) · lead 0 = same day, 7 = a week ahead._

### High temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 2.7 | 2.8 | 2.8 | 3.1 | 3.2 | 3.3 | 4.0 | 5.0* | — |
| open-meteo-ecmwf | 3.0 | 2.9 | 3.4 | 3.9 | 4.0 | 5.2 | 5.0 | 5.7 | 7.7 |
| open-meteo-gfs | 2.7 | 3.5 | 3.5 | 3.5 | 3.4 | 4.5 | 5.4 | 5.9 | 7.9 |
| persistence | 5.6 | 7.3 | 8.7 | 9.1 | 9.3 | 8.7 | 8.3 | 9.0 | 8.4 |

### High temperature — average error (°F, + = forecast ran warm)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | -2.6 | -2.0 | -2.0 | -2.1 | -2.1 | -2.3 | -2.2 | -5.0* | — |
| open-meteo-ecmwf | -2.8 | -2.5 | -2.9 | -3.4 | -3.2 | -3.8 | -3.6 | -3.9 | -4.9 |
| open-meteo-gfs | -2.4 | -3.1 | -2.7 | -3.2 | -2.7 | -4.0 | -4.2 | -4.8 | -5.9 |
| persistence | 2.0 | 1.1 | 1.5 | 2.1 | 2.2 | 2.4 | 2.6 | 2.9 | 3.6 |

### Low temperature — average miss (°F, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 3.9* | 3.6 | 3.6 | 3.5 | 3.9 | 4.4 | 5.2 | 5.4 | — |
| open-meteo-ecmwf | 4.6 | 4.6 | 4.7 | 4.8 | 4.9 | 5.0 | 5.6 | 6.3 | 7.0 |
| open-meteo-gfs | 3.7 | 4.2 | 4.2 | 4.9 | 5.2 | 5.3 | 5.5 | 6.2 | 8.2 |
| persistence | 5.5 | 8.8 | 9.6 | 9.4 | 9.4 | 9.4 | 8.6 | 9.0 | 9.5 |

### Rain chance — Brier score (0 perfect, 0.25 = always saying 50%)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 0.049 | 0.109 | 0.078 | 0.087 | 0.080 | 0.110 | 0.129 | 0.186* | — |
| open-meteo-ecmwf | 0.029 | 0.058 | 0.069 | 0.067 | 0.062 | 0.079 | 0.093 | 0.121 | 0.179 |
| open-meteo-gfs | 0.053 | 0.086 | 0.082 | 0.066 | 0.063 | 0.077 | 0.108 | 0.120 | 0.147 |
| persistence | 0.161 | 0.333 | 0.356 | 0.345 | 0.333 | 0.304 | 0.309 | 0.333 | 0.366 |

### Rain — % of days the 50% call was right

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 90 | 83 | 86 | 84 | 91 | 84 | 80 | 50* | — |
| open-meteo-ecmwf | 97 | 92 | 92 | 91 | 89 | 88 | 85 | 87 | 77 |
| open-meteo-gfs | 90 | 85 | 86 | 90 | 89 | 88 | 85 | 81 | 80 |
| persistence | 84 | 67 | 64 | 66 | 67 | 70 | 69 | 67 | 63 |

### Rain amount — average miss (inches, lower is better)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | — | — | — | — | — | — | — | — | — |
| open-meteo-ecmwf | 0.01 | 0.06 | 0.05 | 0.09 | 0.10 | 0.12 | 0.12 | 0.07 | 0.17 |
| open-meteo-gfs | 0.01 | 0.03 | 0.03 | 0.08 | 0.07 | 0.08 | 0.12 | 0.18 | 0.15 |
| persistence | 0.03 | 0.11 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.11 |

### Days behind each number (high-temperature count)

| Source | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8-14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nws | 31 | 60 | 59 | 58 | 57 | 56 | 55 | 2 | 0 |
| open-meteo-ecmwf | 30 | 60 | 59 | 58 | 57 | 56 | 55 | 54 | 318 |
| open-meteo-gfs | 29 | 60 | 59 | 58 | 57 | 56 | 55 | 54 | 350 |
| persistence | 31 | 60 | 59 | 58 | 57 | 56 | 55 | 54 | 350 |

`*` = fewer than 10 days, treat as noise. `persistence` repeats the last known actual; a forecaster that cannot beat it is adding nothing. A rain day is 0.01 in or more at the station.
