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
| weather_tmax | model | 1 | 41 | 0 | 3.594 (n=41) | 0.59 (n=41) | 0.21 (n=41) |
| weather_tmax | model | 2 | 40 | 0 | 4.310 (n=40) | 0.53 (n=40) | 0.03 (n=40) |
| weather_tmax | model | 3 | 39 | 0 | 4.533 (n=39) | 0.41 (n=39) | 0.08 (n=39) |
| weather_tmax | model | 4 | 38 | 0 | 4.681 (n=38) | 0.47 (n=38) | 0.10 (n=38) |
| weather_tmax | model | 5 | 37 | 0 | 4.250 (n=37) | 0.46 (n=37) | 0.17 (n=37) |
| weather_tmax | model | 6 | 36 | 0 | 4.535 (n=36) | 0.39 (n=36) | 0.08 (n=36) |
| weather_tmax | model | 7 | 35 | 0 | 4.320 (n=35) | 0.54 (n=35) | 0.06 (n=35) |
| weather_tmax | persistence | 1 | 41 | 0 | 4.807 (n=41) | 0.29 (n=41) | - (n=0) |
| weather_tmax | persistence | 2 | 40 | 0 | 5.458 (n=40) | 0.35 (n=40) | - (n=0) |
| weather_tmax | persistence | 3 | 39 | 0 | 5.795 (n=39) | 0.44 (n=39) | - (n=0) |
| weather_tmax | persistence | 4 | 38 | 0 | 5.718 (n=38) | 0.39 (n=38) | - (n=0) |
| weather_tmax | persistence | 5 | 37 | 0 | 5.316 (n=37) | 0.46 (n=37) | - (n=0) |
| weather_tmax | persistence | 6 | 36 | 0 | 4.928 (n=36) | 0.58 (n=36) | - (n=0) |
| weather_tmax | persistence | 7 | 35 | 0 | 5.100 (n=35) | 0.60 (n=35) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 41 | 0 | 4.549 (n=41) | 0.71 (n=41) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 40 | 0 | 4.463 (n=40) | 0.70 (n=40) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 39 | 0 | 4.949 (n=39) | 0.62 (n=39) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 38 | 0 | 5.192 (n=38) | 0.58 (n=38) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 37 | 0 | 5.138 (n=37) | 0.57 (n=37) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 36 | 0 | 5.178 (n=36) | 0.58 (n=36) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 35 | 0 | 4.594 (n=35) | 0.63 (n=35) | - (n=0) |
| air_quality_aqi | model | 1 | 43 | 0 | 13.087 (n=43) | 0.72 (n=43) | 0.27 (n=43) |
| air_quality_aqi | model | 2 | 42 | 0 | 13.622 (n=42) | 0.67 (n=42) | 0.27 (n=42) |
| air_quality_aqi | model | 3 | 41 | 0 | 14.416 (n=41) | 0.71 (n=41) | 0.25 (n=41) |
| air_quality_aqi | model | 4 | 40 | 0 | 13.452 (n=40) | 0.68 (n=40) | 0.27 (n=40) |
| air_quality_aqi | model | 5 | 39 | 0 | 11.726 (n=39) | 0.74 (n=39) | 0.37 (n=39) |
| air_quality_aqi | model | 6 | 38 | 0 | 11.234 (n=38) | 0.79 (n=38) | 0.32 (n=38) |
| air_quality_aqi | model | 7 | 37 | 0 | 12.699 (n=37) | 0.73 (n=37) | 0.26 (n=37) |
| air_quality_aqi | persistence | 1 | 43 | 0 | 18.396 (n=43) | 0.60 (n=43) | - (n=0) |
| air_quality_aqi | persistence | 2 | 42 | 0 | 19.944 (n=42) | 0.64 (n=42) | - (n=0) |
| air_quality_aqi | persistence | 3 | 41 | 0 | 19.834 (n=41) | 0.63 (n=41) | - (n=0) |
| air_quality_aqi | persistence | 4 | 40 | 0 | 19.283 (n=40) | 0.70 (n=40) | - (n=0) |
| air_quality_aqi | persistence | 5 | 39 | 0 | 19.591 (n=39) | 0.64 (n=39) | - (n=0) |
| air_quality_aqi | persistence | 6 | 38 | 0 | 17.236 (n=38) | 0.71 (n=38) | - (n=0) |
| air_quality_aqi | persistence | 7 | 37 | 0 | 17.169 (n=37) | 0.68 (n=37) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 43 | 0 | 17.823 (n=43) | 0.72 (n=43) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 42 | 0 | 18.721 (n=42) | 0.69 (n=42) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 41 | 0 | 19.181 (n=41) | 0.68 (n=41) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 40 | 0 | 18.307 (n=40) | 0.68 (n=40) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 39 | 0 | 18.692 (n=39) | 0.69 (n=39) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 38 | 0 | 16.531 (n=38) | 0.74 (n=38) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 37 | 0 | 17.296 (n=37) | 0.62 (n=37) | - (n=0) |
| electricity_peak_mw | model | 1 | 40 | 0 | 2494.764 (n=40) | 0.82 (n=40) | 0.10 (n=40) |
| electricity_peak_mw | model | 2 | 39 | 0 | 2380.806 (n=39) | 0.87 (n=39) | 0.25 (n=39) |
| electricity_peak_mw | model | 3 | 38 | 0 | 2924.334 (n=38) | 0.84 (n=38) | 0.14 (n=38) |
| electricity_peak_mw | model | 4 | 37 | 0 | 2374.775 (n=37) | 0.89 (n=37) | 0.29 (n=37) |
| electricity_peak_mw | model | 5 | 36 | 0 | 2447.710 (n=36) | 0.83 (n=36) | 0.24 (n=36) |
| electricity_peak_mw | model | 6 | 35 | 0 | 2784.639 (n=35) | 0.91 (n=35) | 0.19 (n=35) |
| electricity_peak_mw | model | 7 | 34 | 0 | 3125.452 (n=34) | 0.85 (n=34) | 0.09 (n=34) |
| electricity_peak_mw | persistence | 1 | 40 | 0 | 2780.325 (n=40) | 0.80 (n=40) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 39 | 0 | 3157.949 (n=39) | 0.87 (n=39) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 38 | 0 | 3398.105 (n=38) | 0.79 (n=38) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 37 | 0 | 3512.676 (n=37) | 0.76 (n=37) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 36 | 0 | 3225.722 (n=36) | 0.83 (n=36) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 35 | 0 | 3450.200 (n=35) | 0.91 (n=35) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 34 | 0 | 3451.206 (n=34) | 0.91 (n=34) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 40 | 0 | 3532.775 (n=40) | 0.90 (n=40) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 39 | 0 | 3582.744 (n=39) | 0.92 (n=39) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 38 | 0 | 3661.447 (n=38) | 0.89 (n=38) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 37 | 0 | 3331.297 (n=37) | 0.92 (n=37) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 36 | 0 | 3643.583 (n=36) | 0.89 (n=36) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 35 | 0 | 3500.429 (n=35) | 0.91 (n=35) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 34 | 0 | 4031.294 (n=34) | 0.91 (n=34) | - (n=0) |
| river_discharge_cfs | model | 1 | 33 | 1 | 191.084 (n=33) | 0.79 (n=33) | -0.53 (n=33) |
| river_discharge_cfs | model | 2 | 33 | 0 | 242.649 (n=33) | 0.64 (n=33) | -0.51 (n=33) |
| river_discharge_cfs | model | 3 | 32 | 1 | 268.327 (n=32) | 0.69 (n=32) | -0.47 (n=32) |
| river_discharge_cfs | model | 4 | 31 | 2 | 297.724 (n=31) | 0.68 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 5 | 31 | 2 | 325.378 (n=31) | 0.68 (n=31) | -0.52 (n=31) |
| river_discharge_cfs | model | 6 | 31 | 1 | 339.650 (n=31) | 0.65 (n=31) | -0.53 (n=31) |
| river_discharge_cfs | model | 7 | 30 | 1 | 311.761 (n=30) | 0.67 (n=30) | -0.42 (n=30) |
| river_discharge_cfs | persistence | 1 | 33 | 1 | 124.781 (n=33) | 0.82 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 33 | 0 | 160.385 (n=33) | 0.79 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 32 | 1 | 182.405 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 31 | 2 | 200.603 (n=31) | 0.71 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 31 | 2 | 213.764 (n=31) | 0.68 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 31 | 1 | 221.704 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 30 | 1 | 225.212 (n=30) | 0.80 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 33 | 1 | 182.677 (n=33) | 0.88 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 33 | 0 | 194.591 (n=33) | 0.79 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 32 | 1 | 204.317 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 31 | 2 | 206.618 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 31 | 2 | 215.089 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 31 | 1 | 221.704 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 30 | 1 | 219.574 (n=30) | 1.00 (n=30) | - (n=0) |
<!-- results:end -->
