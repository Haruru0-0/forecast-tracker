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
| weather_tmax | model | 1 | 40 | 0 | 3.638 (n=40) | 0.57 (n=40) | 0.21 (n=40) |
| weather_tmax | model | 2 | 39 | 0 | 4.365 (n=39) | 0.51 (n=39) | 0.03 (n=39) |
| weather_tmax | model | 3 | 38 | 0 | 4.450 (n=38) | 0.42 (n=38) | 0.11 (n=38) |
| weather_tmax | model | 4 | 37 | 0 | 4.614 (n=37) | 0.49 (n=37) | 0.12 (n=37) |
| weather_tmax | model | 5 | 36 | 0 | 4.116 (n=36) | 0.47 (n=36) | 0.21 (n=36) |
| weather_tmax | model | 6 | 35 | 0 | 4.454 (n=35) | 0.40 (n=35) | 0.11 (n=35) |
| weather_tmax | model | 7 | 34 | 0 | 4.206 (n=34) | 0.56 (n=34) | 0.06 (n=34) |
| weather_tmax | persistence | 1 | 40 | 0 | 4.820 (n=40) | 0.30 (n=40) | - (n=0) |
| weather_tmax | persistence | 2 | 39 | 0 | 5.487 (n=39) | 0.36 (n=39) | - (n=0) |
| weather_tmax | persistence | 3 | 38 | 0 | 5.774 (n=38) | 0.42 (n=38) | - (n=0) |
| weather_tmax | persistence | 4 | 37 | 0 | 5.816 (n=37) | 0.38 (n=37) | - (n=0) |
| weather_tmax | persistence | 5 | 36 | 0 | 5.425 (n=36) | 0.44 (n=36) | - (n=0) |
| weather_tmax | persistence | 6 | 35 | 0 | 5.006 (n=35) | 0.57 (n=35) | - (n=0) |
| weather_tmax | persistence | 7 | 34 | 0 | 5.191 (n=34) | 0.59 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 40 | 0 | 4.593 (n=40) | 0.70 (n=40) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 39 | 0 | 4.505 (n=39) | 0.69 (n=39) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 38 | 0 | 5.005 (n=38) | 0.61 (n=38) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 37 | 0 | 5.257 (n=37) | 0.57 (n=37) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 36 | 0 | 5.242 (n=36) | 0.56 (n=36) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 35 | 0 | 5.069 (n=35) | 0.60 (n=35) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 34 | 0 | 4.465 (n=34) | 0.65 (n=34) | - (n=0) |
| air_quality_aqi | model | 1 | 42 | 0 | 13.346 (n=42) | 0.71 (n=42) | 0.24 (n=42) |
| air_quality_aqi | model | 2 | 41 | 0 | 13.949 (n=41) | 0.66 (n=41) | 0.24 (n=41) |
| air_quality_aqi | model | 3 | 40 | 0 | 14.625 (n=40) | 0.70 (n=40) | 0.23 (n=40) |
| air_quality_aqi | model | 4 | 39 | 0 | 13.654 (n=39) | 0.67 (n=39) | 0.24 (n=39) |
| air_quality_aqi | model | 5 | 38 | 0 | 11.967 (n=38) | 0.74 (n=38) | 0.35 (n=38) |
| air_quality_aqi | model | 6 | 37 | 0 | 11.505 (n=37) | 0.78 (n=37) | 0.31 (n=37) |
| air_quality_aqi | model | 7 | 36 | 0 | 12.928 (n=36) | 0.72 (n=36) | 0.25 (n=36) |
| air_quality_aqi | persistence | 1 | 42 | 0 | 18.505 (n=42) | 0.60 (n=42) | - (n=0) |
| air_quality_aqi | persistence | 2 | 41 | 0 | 20.089 (n=41) | 0.63 (n=41) | - (n=0) |
| air_quality_aqi | persistence | 3 | 40 | 0 | 20.329 (n=40) | 0.62 (n=40) | - (n=0) |
| air_quality_aqi | persistence | 4 | 39 | 0 | 19.616 (n=39) | 0.69 (n=39) | - (n=0) |
| air_quality_aqi | persistence | 5 | 38 | 0 | 19.319 (n=38) | 0.66 (n=38) | - (n=0) |
| air_quality_aqi | persistence | 6 | 37 | 0 | 16.721 (n=37) | 0.73 (n=37) | - (n=0) |
| air_quality_aqi | persistence | 7 | 36 | 0 | 17.348 (n=36) | 0.67 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 42 | 0 | 17.534 (n=42) | 0.74 (n=42) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 41 | 0 | 18.447 (n=41) | 0.71 (n=41) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 40 | 0 | 18.912 (n=40) | 0.70 (n=40) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 39 | 0 | 18.008 (n=39) | 0.69 (n=39) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 38 | 0 | 18.395 (n=38) | 0.71 (n=38) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 37 | 0 | 16.864 (n=37) | 0.73 (n=37) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 36 | 0 | 17.659 (n=36) | 0.61 (n=36) | - (n=0) |
| electricity_peak_mw | model | 1 | 39 | 0 | 2513.449 (n=39) | 0.82 (n=39) | 0.10 (n=39) |
| electricity_peak_mw | model | 2 | 38 | 0 | 2412.021 (n=38) | 0.87 (n=38) | 0.24 (n=38) |
| electricity_peak_mw | model | 3 | 37 | 0 | 2902.132 (n=37) | 0.84 (n=37) | 0.12 (n=37) |
| electricity_peak_mw | model | 4 | 36 | 0 | 2334.476 (n=36) | 0.89 (n=36) | 0.31 (n=36) |
| electricity_peak_mw | model | 5 | 35 | 0 | 2424.930 (n=35) | 0.83 (n=35) | 0.26 (n=35) |
| electricity_peak_mw | model | 6 | 34 | 0 | 2763.865 (n=34) | 0.91 (n=34) | 0.19 (n=34) |
| electricity_peak_mw | model | 7 | 33 | 0 | 3082.574 (n=33) | 0.85 (n=33) | 0.13 (n=33) |
| electricity_peak_mw | persistence | 1 | 39 | 0 | 2803.821 (n=39) | 0.79 (n=39) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 38 | 0 | 3192.000 (n=38) | 0.87 (n=38) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 37 | 0 | 3310.216 (n=37) | 0.81 (n=37) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 36 | 0 | 3599.639 (n=36) | 0.75 (n=36) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 35 | 0 | 3271.914 (n=35) | 0.83 (n=35) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 34 | 0 | 3429.147 (n=34) | 0.91 (n=34) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 33 | 0 | 3540.545 (n=33) | 0.91 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 39 | 0 | 3582.103 (n=39) | 0.90 (n=39) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 38 | 0 | 3634.684 (n=38) | 0.92 (n=38) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 37 | 0 | 3716.919 (n=37) | 0.89 (n=37) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 36 | 0 | 3379.139 (n=36) | 0.92 (n=36) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 35 | 0 | 3701.714 (n=35) | 0.89 (n=35) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 34 | 0 | 3537.206 (n=34) | 0.91 (n=34) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 33 | 0 | 4085.273 (n=33) | 0.91 (n=33) | - (n=0) |
| river_discharge_cfs | model | 1 | 33 | 0 | 191.084 (n=33) | 0.79 (n=33) | -0.53 (n=33) |
| river_discharge_cfs | model | 2 | 33 | 0 | 242.649 (n=33) | 0.64 (n=33) | -0.51 (n=33) |
| river_discharge_cfs | model | 3 | 32 | 1 | 268.327 (n=32) | 0.69 (n=32) | -0.47 (n=32) |
| river_discharge_cfs | model | 4 | 31 | 2 | 297.724 (n=31) | 0.68 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 5 | 31 | 1 | 325.378 (n=31) | 0.68 (n=31) | -0.52 (n=31) |
| river_discharge_cfs | model | 6 | 31 | 0 | 339.650 (n=31) | 0.65 (n=31) | -0.53 (n=31) |
| river_discharge_cfs | model | 7 | 30 | 1 | 311.761 (n=30) | 0.67 (n=30) | -0.42 (n=30) |
| river_discharge_cfs | persistence | 1 | 33 | 0 | 124.781 (n=33) | 0.82 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 33 | 0 | 160.385 (n=33) | 0.79 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 32 | 1 | 182.405 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 31 | 2 | 200.603 (n=31) | 0.71 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 31 | 1 | 213.764 (n=31) | 0.68 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 31 | 0 | 221.704 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 30 | 1 | 225.212 (n=30) | 0.80 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 33 | 0 | 182.677 (n=33) | 0.88 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 33 | 0 | 194.591 (n=33) | 0.79 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 32 | 1 | 204.317 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 31 | 2 | 206.618 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 31 | 1 | 215.089 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 31 | 0 | 221.704 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 30 | 1 | 219.574 (n=30) | 1.00 (n=30) | - (n=0) |
<!-- results:end -->
