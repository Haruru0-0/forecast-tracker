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
| weather_tmax | model | 1 | 38 | 0 | 3.573 (n=38) | 0.58 (n=38) | 0.23 (n=38) |
| weather_tmax | model | 2 | 37 | 0 | 4.290 (n=37) | 0.51 (n=37) | 0.06 (n=37) |
| weather_tmax | model | 3 | 36 | 0 | 4.276 (n=36) | 0.44 (n=36) | 0.16 (n=36) |
| weather_tmax | model | 4 | 35 | 0 | 4.441 (n=35) | 0.51 (n=35) | 0.17 (n=35) |
| weather_tmax | model | 5 | 34 | 0 | 3.925 (n=34) | 0.50 (n=34) | 0.27 (n=34) |
| weather_tmax | model | 6 | 34 | 0 | 4.436 (n=34) | 0.41 (n=34) | 0.12 (n=34) |
| weather_tmax | model | 7 | 33 | 0 | 4.080 (n=33) | 0.58 (n=33) | 0.05 (n=33) |
| weather_tmax | persistence | 1 | 38 | 0 | 4.650 (n=38) | 0.32 (n=38) | - (n=0) |
| weather_tmax | persistence | 2 | 37 | 0 | 5.532 (n=37) | 0.32 (n=37) | - (n=0) |
| weather_tmax | persistence | 3 | 36 | 0 | 5.969 (n=36) | 0.39 (n=36) | - (n=0) |
| weather_tmax | persistence | 4 | 35 | 0 | 6.103 (n=35) | 0.34 (n=35) | - (n=0) |
| weather_tmax | persistence | 5 | 34 | 0 | 5.585 (n=34) | 0.44 (n=34) | - (n=0) |
| weather_tmax | persistence | 6 | 34 | 0 | 5.026 (n=34) | 0.59 (n=34) | - (n=0) |
| weather_tmax | persistence | 7 | 33 | 0 | 5.324 (n=33) | 0.58 (n=33) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 38 | 0 | 4.674 (n=38) | 0.68 (n=38) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 37 | 0 | 4.584 (n=37) | 0.68 (n=37) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 36 | 0 | 5.114 (n=36) | 0.58 (n=36) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 35 | 0 | 5.383 (n=35) | 0.54 (n=35) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 34 | 0 | 5.391 (n=34) | 0.56 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 34 | 0 | 5.026 (n=34) | 0.59 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 33 | 0 | 4.300 (n=33) | 0.67 (n=33) | - (n=0) |
| air_quality_aqi | model | 1 | 40 | 0 | 13.607 (n=40) | 0.70 (n=40) | 0.22 (n=40) |
| air_quality_aqi | model | 2 | 39 | 0 | 14.158 (n=39) | 0.64 (n=39) | 0.23 (n=39) |
| air_quality_aqi | model | 3 | 38 | 0 | 14.876 (n=38) | 0.68 (n=38) | 0.21 (n=38) |
| air_quality_aqi | model | 4 | 37 | 0 | 13.851 (n=37) | 0.65 (n=37) | 0.22 (n=37) |
| air_quality_aqi | model | 5 | 36 | 0 | 12.400 (n=36) | 0.72 (n=36) | 0.32 (n=36) |
| air_quality_aqi | model | 6 | 36 | 0 | 11.543 (n=36) | 0.78 (n=36) | 0.33 (n=36) |
| air_quality_aqi | model | 7 | 35 | 0 | 13.110 (n=35) | 0.71 (n=35) | 0.26 (n=35) |
| air_quality_aqi | persistence | 1 | 40 | 0 | 18.577 (n=40) | 0.60 (n=40) | - (n=0) |
| air_quality_aqi | persistence | 2 | 39 | 0 | 20.439 (n=39) | 0.62 (n=39) | - (n=0) |
| air_quality_aqi | persistence | 3 | 38 | 0 | 20.244 (n=38) | 0.63 (n=38) | - (n=0) |
| air_quality_aqi | persistence | 4 | 37 | 0 | 19.004 (n=37) | 0.70 (n=37) | - (n=0) |
| air_quality_aqi | persistence | 5 | 36 | 0 | 19.207 (n=36) | 0.64 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 6 | 36 | 0 | 17.143 (n=36) | 0.72 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 7 | 35 | 0 | 17.705 (n=35) | 0.66 (n=35) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 40 | 0 | 17.344 (n=40) | 0.72 (n=40) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 39 | 0 | 18.299 (n=39) | 0.69 (n=39) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 38 | 0 | 18.785 (n=38) | 0.68 (n=38) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 37 | 0 | 17.828 (n=37) | 0.68 (n=37) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 36 | 0 | 18.232 (n=36) | 0.69 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 36 | 0 | 17.143 (n=36) | 0.72 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 35 | 0 | 17.702 (n=35) | 0.60 (n=35) | - (n=0) |
| electricity_peak_mw | model | 1 | 37 | 0 | 2319.375 (n=37) | 0.86 (n=37) | 0.09 (n=37) |
| electricity_peak_mw | model | 2 | 36 | 0 | 2243.768 (n=36) | 0.86 (n=36) | 0.23 (n=36) |
| electricity_peak_mw | model | 3 | 35 | 0 | 2695.053 (n=35) | 0.89 (n=35) | 0.15 (n=35) |
| electricity_peak_mw | model | 4 | 34 | 0 | 2038.141 (n=34) | 0.94 (n=34) | 0.35 (n=34) |
| electricity_peak_mw | model | 5 | 33 | 0 | 2157.903 (n=33) | 0.88 (n=33) | 0.28 (n=33) |
| electricity_peak_mw | model | 6 | 33 | 0 | 2639.132 (n=33) | 0.94 (n=33) | 0.22 (n=33) |
| electricity_peak_mw | model | 7 | 32 | 0 | 2991.406 (n=32) | 0.88 (n=32) | 0.11 (n=32) |
| electricity_peak_mw | persistence | 1 | 37 | 0 | 2544.568 (n=37) | 0.81 (n=37) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 36 | 0 | 2905.944 (n=36) | 0.92 (n=36) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 35 | 0 | 3166.771 (n=35) | 0.83 (n=35) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 34 | 0 | 3335.235 (n=34) | 0.79 (n=34) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 33 | 0 | 3013.152 (n=33) | 0.88 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 33 | 0 | 3370.485 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 32 | 0 | 3355.031 (n=32) | 0.94 (n=32) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 37 | 0 | 3368.081 (n=37) | 0.95 (n=37) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 36 | 0 | 3417.639 (n=36) | 0.97 (n=36) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 35 | 0 | 3498.371 (n=35) | 0.94 (n=35) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 34 | 0 | 3134.294 (n=34) | 0.97 (n=34) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 33 | 0 | 3469.000 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 33 | 0 | 3370.485 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 32 | 0 | 3946.594 (n=32) | 0.94 (n=32) | - (n=0) |
| river_discharge_cfs | model | 1 | 33 | 0 | 191.084 (n=33) | 0.79 (n=33) | -0.53 (n=33) |
| river_discharge_cfs | model | 2 | 33 | 0 | 242.649 (n=33) | 0.64 (n=33) | -0.51 (n=33) |
| river_discharge_cfs | model | 3 | 32 | 0 | 268.327 (n=32) | 0.69 (n=32) | -0.47 (n=32) |
| river_discharge_cfs | model | 4 | 31 | 0 | 297.724 (n=31) | 0.68 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 5 | 31 | 0 | 325.378 (n=31) | 0.68 (n=31) | -0.52 (n=31) |
| river_discharge_cfs | model | 6 | 31 | 0 | 339.650 (n=31) | 0.65 (n=31) | -0.53 (n=31) |
| river_discharge_cfs | model | 7 | 30 | 0 | 311.761 (n=30) | 0.67 (n=30) | -0.42 (n=30) |
| river_discharge_cfs | persistence | 1 | 33 | 0 | 124.781 (n=33) | 0.82 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 33 | 0 | 160.385 (n=33) | 0.79 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 32 | 0 | 182.405 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 31 | 0 | 200.603 (n=31) | 0.71 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 31 | 0 | 213.764 (n=31) | 0.68 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 31 | 0 | 221.704 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 30 | 0 | 225.212 (n=30) | 0.80 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 33 | 0 | 182.677 (n=33) | 0.88 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 33 | 0 | 194.591 (n=33) | 0.79 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 32 | 0 | 204.317 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 31 | 0 | 206.618 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 31 | 0 | 215.089 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 31 | 0 | 221.704 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 30 | 0 | 219.574 (n=30) | 1.00 (n=30) | - (n=0) |
<!-- results:end -->
