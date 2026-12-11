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
| weather_tmax | model | 1 | 34 | 0 | 3.699 (n=34) | 0.53 (n=34) | 0.18 (n=34) |
| weather_tmax | model | 2 | 33 | 0 | 4.356 (n=33) | 0.48 (n=33) | 0.06 (n=33) |
| weather_tmax | model | 3 | 32 | 0 | 4.373 (n=32) | 0.41 (n=32) | 0.13 (n=32) |
| weather_tmax | model | 4 | 31 | 0 | 4.591 (n=31) | 0.48 (n=31) | 0.13 (n=31) |
| weather_tmax | model | 5 | 30 | 0 | 4.170 (n=30) | 0.43 (n=30) | 0.22 (n=30) |
| weather_tmax | model | 6 | 29 | 0 | 4.485 (n=29) | 0.34 (n=29) | 0.09 (n=29) |
| weather_tmax | model | 7 | 28 | 0 | 4.138 (n=28) | 0.54 (n=28) | 0.11 (n=28) |
| weather_tmax | persistence | 1 | 34 | 0 | 4.515 (n=34) | 0.35 (n=34) | - (n=0) |
| weather_tmax | persistence | 2 | 33 | 0 | 5.436 (n=33) | 0.30 (n=33) | - (n=0) |
| weather_tmax | persistence | 3 | 32 | 0 | 6.059 (n=32) | 0.38 (n=32) | - (n=0) |
| weather_tmax | persistence | 4 | 31 | 0 | 6.032 (n=31) | 0.35 (n=31) | - (n=0) |
| weather_tmax | persistence | 5 | 30 | 0 | 5.390 (n=30) | 0.47 (n=30) | - (n=0) |
| weather_tmax | persistence | 6 | 29 | 0 | 4.948 (n=29) | 0.59 (n=29) | - (n=0) |
| weather_tmax | persistence | 7 | 28 | 0 | 4.975 (n=28) | 0.57 (n=28) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 34 | 0 | 4.656 (n=34) | 0.68 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 33 | 0 | 4.612 (n=33) | 0.67 (n=33) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 32 | 0 | 5.022 (n=32) | 0.59 (n=32) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 31 | 0 | 5.297 (n=31) | 0.55 (n=31) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 30 | 0 | 5.333 (n=30) | 0.57 (n=30) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 29 | 0 | 4.948 (n=29) | 0.59 (n=29) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 28 | 0 | 4.675 (n=28) | 0.61 (n=28) | - (n=0) |
| air_quality_aqi | model | 1 | 36 | 0 | 13.971 (n=36) | 0.69 (n=36) | 0.23 (n=36) |
| air_quality_aqi | model | 2 | 35 | 0 | 13.873 (n=35) | 0.66 (n=35) | 0.27 (n=35) |
| air_quality_aqi | model | 3 | 34 | 0 | 14.375 (n=34) | 0.71 (n=34) | 0.25 (n=34) |
| air_quality_aqi | model | 4 | 33 | 0 | 13.689 (n=33) | 0.64 (n=33) | 0.26 (n=33) |
| air_quality_aqi | model | 5 | 32 | 0 | 12.214 (n=32) | 0.72 (n=32) | 0.35 (n=32) |
| air_quality_aqi | model | 6 | 31 | 0 | 11.108 (n=31) | 0.77 (n=31) | 0.38 (n=31) |
| air_quality_aqi | model | 7 | 30 | 0 | 13.085 (n=30) | 0.70 (n=30) | 0.28 (n=30) |
| air_quality_aqi | persistence | 1 | 36 | 0 | 18.098 (n=36) | 0.61 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 2 | 35 | 0 | 18.939 (n=35) | 0.66 (n=35) | - (n=0) |
| air_quality_aqi | persistence | 3 | 34 | 0 | 19.112 (n=34) | 0.65 (n=34) | - (n=0) |
| air_quality_aqi | persistence | 4 | 33 | 0 | 18.847 (n=33) | 0.70 (n=33) | - (n=0) |
| air_quality_aqi | persistence | 5 | 32 | 0 | 19.611 (n=32) | 0.62 (n=32) | - (n=0) |
| air_quality_aqi | persistence | 6 | 31 | 0 | 18.009 (n=31) | 0.71 (n=31) | - (n=0) |
| air_quality_aqi | persistence | 7 | 30 | 0 | 19.001 (n=30) | 0.60 (n=30) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 36 | 0 | 18.585 (n=36) | 0.69 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 35 | 0 | 19.114 (n=35) | 0.69 (n=35) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 34 | 0 | 19.300 (n=34) | 0.68 (n=34) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 33 | 0 | 18.454 (n=33) | 0.67 (n=33) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 32 | 0 | 18.704 (n=32) | 0.69 (n=32) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 31 | 0 | 18.009 (n=31) | 0.71 (n=31) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 30 | 0 | 18.224 (n=30) | 0.60 (n=30) | - (n=0) |
| electricity_peak_mw | model | 1 | 33 | 0 | 2313.755 (n=33) | 0.85 (n=33) | 0.14 (n=33) |
| electricity_peak_mw | model | 2 | 32 | 0 | 2226.266 (n=32) | 0.84 (n=32) | 0.21 (n=32) |
| electricity_peak_mw | model | 3 | 31 | 0 | 2648.003 (n=31) | 0.87 (n=31) | 0.14 (n=31) |
| electricity_peak_mw | model | 4 | 30 | 0 | 2012.614 (n=30) | 0.93 (n=30) | 0.35 (n=30) |
| electricity_peak_mw | model | 5 | 29 | 0 | 2206.393 (n=29) | 0.86 (n=29) | 0.32 (n=29) |
| electricity_peak_mw | model | 6 | 28 | 0 | 2545.630 (n=28) | 0.93 (n=28) | 0.24 (n=28) |
| electricity_peak_mw | model | 7 | 28 | 0 | 3056.066 (n=28) | 0.86 (n=28) | 0.07 (n=28) |
| electricity_peak_mw | persistence | 1 | 33 | 0 | 2687.515 (n=33) | 0.79 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 32 | 0 | 2835.344 (n=32) | 0.91 (n=32) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 31 | 0 | 3068.194 (n=31) | 0.84 (n=31) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 30 | 0 | 3401.667 (n=30) | 0.80 (n=30) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 29 | 0 | 3265.862 (n=29) | 0.86 (n=29) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 28 | 0 | 3352.071 (n=28) | 0.93 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 28 | 0 | 3271.107 (n=28) | 0.96 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 33 | 0 | 3269.455 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 32 | 0 | 3372.156 (n=32) | 0.97 (n=32) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 31 | 0 | 3571.323 (n=31) | 0.94 (n=31) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 30 | 0 | 3075.267 (n=30) | 0.97 (n=30) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 29 | 0 | 3548.207 (n=29) | 0.93 (n=29) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 28 | 0 | 3352.071 (n=28) | 0.93 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 28 | 0 | 4223.143 (n=28) | 0.93 (n=28) | - (n=0) |
| river_discharge_cfs | model | 1 | 31 | 0 | 178.828 (n=31) | 0.81 (n=31) | -0.35 (n=31) |
| river_discharge_cfs | model | 2 | 30 | 0 | 231.151 (n=30) | 0.67 (n=30) | -0.43 (n=30) |
| river_discharge_cfs | model | 3 | 29 | 0 | 251.703 (n=29) | 0.72 (n=29) | -0.43 (n=29) |
| river_discharge_cfs | model | 4 | 28 | 0 | 250.582 (n=28) | 0.75 (n=28) | -0.30 (n=28) |
| river_discharge_cfs | model | 5 | 27 | 0 | 262.974 (n=27) | 0.78 (n=27) | -0.32 (n=27) |
| river_discharge_cfs | model | 6 | 26 | 0 | 268.191 (n=26) | 0.77 (n=26) | -0.30 (n=26) |
| river_discharge_cfs | model | 7 | 26 | 0 | 269.029 (n=26) | 0.77 (n=26) | -0.22 (n=26) |
| river_discharge_cfs | persistence | 1 | 31 | 0 | 132.294 (n=31) | 0.81 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 30 | 0 | 161.904 (n=30) | 0.80 (n=30) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 29 | 0 | 175.915 (n=29) | 0.76 (n=29) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 28 | 0 | 197.596 (n=28) | 0.75 (n=28) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 27 | 0 | 205.541 (n=27) | 0.74 (n=27) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 26 | 0 | 206.517 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 26 | 0 | 219.918 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 31 | 0 | 177.142 (n=31) | 0.87 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 30 | 0 | 186.613 (n=30) | 0.80 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 29 | 0 | 192.128 (n=29) | 0.79 (n=29) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 28 | 0 | 192.378 (n=28) | 0.79 (n=28) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 27 | 0 | 198.752 (n=27) | 0.78 (n=27) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 26 | 0 | 206.517 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 26 | 0 | 233.874 (n=26) | 1.00 (n=26) | - (n=0) |
<!-- results:end -->
