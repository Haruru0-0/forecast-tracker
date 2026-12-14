# forecast-tracker

A self-updating forecast scoreboard. Every day a GitHub Actions job pulls fresh public data (Houston weather and air quality, ERCOT electricity demand, a Buffalo Bayou river gauge), issues 1 to 7 day forecasts from a gradient-boosting model and two baselines, and scores earlier forecasts once the real values arrive. The results are published as a static page on GitHub Pages, with every forecast kept in the repository so anyone can audit it.

Live page: https://haruru0-0.github.io/forecast-tracker/ (status header, section index, per-horizon scoreboard, model vs baseline, and a separate backtest).

## How forecasts are kept honest

Forecast and outcome files are append-only: a published row is never edited or deleted, so a forecast cannot be quietly rewritten after the answer is known. CI runs `python -m ftracker.immutability` on every push and pull request and fails if any existing data row was changed or removed, and the daily workflow runs the same check before it pushes.

## Series

- `weather_tmax`: daily maximum temperature in Houston (Open-Meteo), degC
- `air_quality_aqi`: daily mean US AQI in Houston (Open-Meteo)
- `electricity_peak_mw`: daily peak ERCOT demand (EIA), MW
- `river_discharge_cfs`: Buffalo Bayou discharge at Houston (USGS 08074000), ft3/s

See `docs/metro.md` for why Houston.

## Run locally

```
pip install -e ".[dev]"
pytest
python -m ftracker.cli daily    # needs EIA_API_KEY in the environment
python -m ftracker.cli site     # builds site/ and results/scoreboard.csv
python scripts/render_readme.py # refreshes the results block below
```

## Results

<!-- results:start -->
| series | method | horizon | n | n missing | MAE (n) | coverage (n) | skill (n) |
|---|---|---|---|---|---|---|---|
| weather_tmax | model | 1 | 36 | 0 | 3.608 (n=36) | 0.56 (n=36) | 0.22 (n=36) |
| weather_tmax | model | 2 | 35 | 0 | 4.247 (n=35) | 0.51 (n=35) | 0.09 (n=35) |
| weather_tmax | model | 3 | 34 | 0 | 4.286 (n=34) | 0.44 (n=34) | 0.18 (n=34) |
| weather_tmax | model | 4 | 34 | 0 | 4.258 (n=34) | 0.53 (n=34) | 0.22 (n=34) |
| weather_tmax | model | 5 | 33 | 0 | 4.032 (n=33) | 0.48 (n=33) | 0.26 (n=33) |
| weather_tmax | model | 6 | 32 | 0 | 4.255 (n=32) | 0.41 (n=32) | 0.18 (n=32) |
| weather_tmax | model | 7 | 31 | 0 | 3.857 (n=31) | 0.58 (n=31) | 0.12 (n=31) |
| weather_tmax | persistence | 1 | 36 | 0 | 4.622 (n=36) | 0.33 (n=36) | - (n=0) |
| weather_tmax | persistence | 2 | 35 | 0 | 5.471 (n=35) | 0.31 (n=35) | - (n=0) |
| weather_tmax | persistence | 3 | 34 | 0 | 6.044 (n=34) | 0.38 (n=34) | - (n=0) |
| weather_tmax | persistence | 4 | 34 | 0 | 6.215 (n=34) | 0.32 (n=34) | - (n=0) |
| weather_tmax | persistence | 5 | 33 | 0 | 5.530 (n=33) | 0.45 (n=33) | - (n=0) |
| weather_tmax | persistence | 6 | 32 | 0 | 5.162 (n=32) | 0.56 (n=32) | - (n=0) |
| weather_tmax | persistence | 7 | 31 | 0 | 5.084 (n=31) | 0.58 (n=31) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 36 | 0 | 4.758 (n=36) | 0.67 (n=36) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 35 | 0 | 4.666 (n=35) | 0.66 (n=35) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 34 | 0 | 5.229 (n=34) | 0.56 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 34 | 0 | 5.435 (n=34) | 0.53 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 33 | 0 | 5.473 (n=33) | 0.55 (n=33) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 32 | 0 | 5.162 (n=32) | 0.56 (n=32) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 31 | 0 | 4.387 (n=31) | 0.65 (n=31) | - (n=0) |
| air_quality_aqi | model | 1 | 38 | 0 | 13.551 (n=38) | 0.71 (n=38) | 0.25 (n=38) |
| air_quality_aqi | model | 2 | 37 | 0 | 14.148 (n=37) | 0.65 (n=37) | 0.26 (n=37) |
| air_quality_aqi | model | 3 | 36 | 0 | 15.002 (n=36) | 0.69 (n=36) | 0.23 (n=36) |
| air_quality_aqi | model | 4 | 36 | 0 | 13.822 (n=36) | 0.64 (n=36) | 0.24 (n=36) |
| air_quality_aqi | model | 5 | 35 | 0 | 12.551 (n=35) | 0.71 (n=35) | 0.32 (n=35) |
| air_quality_aqi | model | 6 | 34 | 0 | 11.536 (n=34) | 0.76 (n=34) | 0.35 (n=34) |
| air_quality_aqi | model | 7 | 33 | 0 | 13.501 (n=33) | 0.70 (n=33) | 0.27 (n=33) |
| air_quality_aqi | persistence | 1 | 38 | 0 | 18.219 (n=38) | 0.61 (n=38) | - (n=0) |
| air_quality_aqi | persistence | 2 | 37 | 0 | 19.361 (n=37) | 0.65 (n=37) | - (n=0) |
| air_quality_aqi | persistence | 3 | 36 | 0 | 19.659 (n=36) | 0.64 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 4 | 36 | 0 | 18.850 (n=36) | 0.69 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 5 | 35 | 0 | 19.411 (n=35) | 0.63 (n=35) | - (n=0) |
| air_quality_aqi | persistence | 6 | 34 | 0 | 17.879 (n=34) | 0.71 (n=34) | - (n=0) |
| air_quality_aqi | persistence | 7 | 33 | 0 | 18.573 (n=33) | 0.64 (n=33) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 38 | 0 | 18.014 (n=38) | 0.71 (n=38) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 37 | 0 | 19.038 (n=37) | 0.68 (n=37) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 36 | 0 | 19.571 (n=36) | 0.67 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 36 | 0 | 18.295 (n=36) | 0.67 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 35 | 0 | 18.518 (n=35) | 0.69 (n=35) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 34 | 0 | 17.879 (n=34) | 0.71 (n=34) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 33 | 0 | 18.521 (n=33) | 0.58 (n=33) | - (n=0) |
| electricity_peak_mw | model | 1 | 35 | 0 | 2359.161 (n=35) | 0.86 (n=35) | 0.10 (n=35) |
| electricity_peak_mw | model | 2 | 34 | 0 | 2152.181 (n=34) | 0.85 (n=34) | 0.26 (n=34) |
| electricity_peak_mw | model | 3 | 33 | 0 | 2620.589 (n=33) | 0.88 (n=33) | 0.16 (n=33) |
| electricity_peak_mw | model | 4 | 33 | 0 | 1953.747 (n=33) | 0.94 (n=33) | 0.36 (n=33) |
| electricity_peak_mw | model | 5 | 32 | 0 | 2131.508 (n=32) | 0.88 (n=32) | 0.30 (n=32) |
| electricity_peak_mw | model | 6 | 31 | 0 | 2559.753 (n=31) | 0.94 (n=31) | 0.22 (n=31) |
| electricity_peak_mw | model | 7 | 30 | 0 | 2993.148 (n=30) | 0.87 (n=30) | 0.09 (n=30) |
| electricity_peak_mw | persistence | 1 | 35 | 0 | 2630.200 (n=35) | 0.80 (n=35) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 34 | 0 | 2917.471 (n=34) | 0.91 (n=34) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 33 | 0 | 3123.970 (n=33) | 0.85 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 33 | 0 | 3364.576 (n=33) | 0.79 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 32 | 0 | 3054.000 (n=32) | 0.88 (n=32) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 31 | 0 | 3302.484 (n=31) | 0.94 (n=31) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 30 | 0 | 3300.433 (n=30) | 0.97 (n=30) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 35 | 0 | 3307.714 (n=35) | 0.94 (n=35) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 34 | 0 | 3358.412 (n=34) | 0.97 (n=34) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 33 | 0 | 3442.242 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 33 | 0 | 3053.848 (n=33) | 0.97 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 32 | 0 | 3481.781 (n=32) | 0.94 (n=32) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 31 | 0 | 3302.484 (n=31) | 0.94 (n=31) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 30 | 0 | 4077.933 (n=30) | 0.93 (n=30) | - (n=0) |
| river_discharge_cfs | model | 1 | 32 | 0 | 185.953 (n=32) | 0.78 (n=32) | -0.45 (n=32) |
| river_discharge_cfs | model | 2 | 31 | 0 | 236.653 (n=31) | 0.65 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 3 | 31 | 0 | 268.190 (n=31) | 0.68 (n=31) | -0.50 (n=31) |
| river_discharge_cfs | model | 4 | 31 | 0 | 297.724 (n=31) | 0.68 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 5 | 30 | 0 | 314.490 (n=30) | 0.70 (n=30) | -0.48 (n=30) |
| river_discharge_cfs | model | 6 | 29 | 0 | 325.808 (n=29) | 0.69 (n=29) | -0.48 (n=29) |
| river_discharge_cfs | model | 7 | 28 | 0 | 288.374 (n=28) | 0.71 (n=28) | -0.31 (n=28) |
| river_discharge_cfs | persistence | 1 | 32 | 0 | 128.476 (n=32) | 0.81 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 31 | 0 | 160.356 (n=31) | 0.81 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 31 | 0 | 178.499 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 31 | 0 | 200.603 (n=31) | 0.71 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 30 | 0 | 217.310 (n=30) | 0.67 (n=30) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 29 | 0 | 220.276 (n=29) | 0.76 (n=29) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 28 | 0 | 231.434 (n=28) | 0.79 (n=28) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 32 | 0 | 179.546 (n=32) | 0.88 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 31 | 0 | 191.506 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 31 | 0 | 204.394 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 31 | 0 | 206.618 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 30 | 0 | 212.829 (n=30) | 0.73 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 29 | 0 | 220.276 (n=29) | 0.76 (n=29) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 28 | 0 | 220.365 (n=28) | 1.00 (n=28) | - (n=0) |
<!-- results:end -->
