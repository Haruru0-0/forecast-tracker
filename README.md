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
| weather_tmax | model | 1 | 42 | 0 | 3.597 (n=42) | 0.60 (n=42) | 0.20 (n=42) |
| weather_tmax | model | 2 | 41 | 0 | 4.252 (n=41) | 0.54 (n=41) | 0.03 (n=41) |
| weather_tmax | model | 3 | 40 | 0 | 4.472 (n=40) | 0.42 (n=40) | 0.08 (n=40) |
| weather_tmax | model | 4 | 39 | 0 | 4.683 (n=39) | 0.49 (n=39) | 0.08 (n=39) |
| weather_tmax | model | 5 | 38 | 0 | 4.276 (n=38) | 0.47 (n=38) | 0.15 (n=38) |
| weather_tmax | model | 6 | 37 | 0 | 4.619 (n=37) | 0.38 (n=37) | 0.04 (n=37) |
| weather_tmax | model | 7 | 36 | 0 | 4.393 (n=36) | 0.53 (n=36) | 0.08 (n=36) |
| weather_tmax | persistence | 1 | 42 | 0 | 4.702 (n=42) | 0.31 (n=42) | - (n=0) |
| weather_tmax | persistence | 2 | 41 | 0 | 5.449 (n=41) | 0.34 (n=41) | - (n=0) |
| weather_tmax | persistence | 3 | 40 | 0 | 5.778 (n=40) | 0.42 (n=40) | - (n=0) |
| weather_tmax | persistence | 4 | 39 | 0 | 5.721 (n=39) | 0.41 (n=39) | - (n=0) |
| weather_tmax | persistence | 5 | 38 | 0 | 5.211 (n=38) | 0.47 (n=38) | - (n=0) |
| weather_tmax | persistence | 6 | 37 | 0 | 4.811 (n=37) | 0.59 (n=37) | - (n=0) |
| weather_tmax | persistence | 7 | 36 | 0 | 5.042 (n=36) | 0.61 (n=36) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 42 | 0 | 4.483 (n=42) | 0.71 (n=42) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 41 | 0 | 4.398 (n=41) | 0.71 (n=41) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 40 | 0 | 4.870 (n=40) | 0.62 (n=40) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 39 | 0 | 5.105 (n=39) | 0.59 (n=39) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 38 | 0 | 5.037 (n=38) | 0.58 (n=38) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 37 | 0 | 5.330 (n=37) | 0.57 (n=37) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 36 | 0 | 4.767 (n=36) | 0.61 (n=36) | - (n=0) |
| air_quality_aqi | model | 1 | 44 | 0 | 13.191 (n=44) | 0.73 (n=44) | 0.25 (n=44) |
| air_quality_aqi | model | 2 | 43 | 0 | 13.716 (n=43) | 0.67 (n=43) | 0.26 (n=43) |
| air_quality_aqi | model | 3 | 42 | 0 | 14.494 (n=42) | 0.71 (n=42) | 0.23 (n=42) |
| air_quality_aqi | model | 4 | 41 | 0 | 13.560 (n=41) | 0.68 (n=41) | 0.25 (n=41) |
| air_quality_aqi | model | 5 | 40 | 0 | 12.013 (n=40) | 0.75 (n=40) | 0.35 (n=40) |
| air_quality_aqi | model | 6 | 39 | 0 | 11.402 (n=39) | 0.79 (n=39) | 0.32 (n=39) |
| air_quality_aqi | model | 7 | 38 | 0 | 12.847 (n=38) | 0.74 (n=38) | 0.26 (n=38) |
| air_quality_aqi | persistence | 1 | 44 | 0 | 18.026 (n=44) | 0.61 (n=44) | - (n=0) |
| air_quality_aqi | persistence | 2 | 43 | 0 | 20.136 (n=43) | 0.63 (n=43) | - (n=0) |
| air_quality_aqi | persistence | 3 | 42 | 0 | 20.038 (n=42) | 0.62 (n=42) | - (n=0) |
| air_quality_aqi | persistence | 4 | 41 | 0 | 19.165 (n=41) | 0.71 (n=41) | - (n=0) |
| air_quality_aqi | persistence | 5 | 40 | 0 | 19.305 (n=40) | 0.65 (n=40) | - (n=0) |
| air_quality_aqi | persistence | 6 | 39 | 0 | 17.193 (n=39) | 0.72 (n=39) | - (n=0) |
| air_quality_aqi | persistence | 7 | 38 | 0 | 17.293 (n=38) | 0.68 (n=38) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 44 | 0 | 17.603 (n=44) | 0.73 (n=44) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 43 | 0 | 18.474 (n=43) | 0.70 (n=43) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 42 | 0 | 18.918 (n=42) | 0.69 (n=42) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 41 | 0 | 18.058 (n=41) | 0.68 (n=41) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 40 | 0 | 18.428 (n=40) | 0.70 (n=40) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 39 | 0 | 16.680 (n=39) | 0.72 (n=39) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 38 | 0 | 17.428 (n=38) | 0.61 (n=38) | - (n=0) |
| electricity_peak_mw | model | 1 | 41 | 0 | 2472.042 (n=41) | 0.83 (n=41) | 0.11 (n=41) |
| electricity_peak_mw | model | 2 | 40 | 0 | 2438.781 (n=40) | 0.88 (n=40) | 0.21 (n=40) |
| electricity_peak_mw | model | 3 | 39 | 0 | 2968.561 (n=39) | 0.85 (n=39) | 0.11 (n=39) |
| electricity_peak_mw | model | 4 | 38 | 0 | 2478.451 (n=38) | 0.87 (n=38) | 0.25 (n=38) |
| electricity_peak_mw | model | 5 | 37 | 0 | 2509.959 (n=37) | 0.84 (n=37) | 0.21 (n=37) |
| electricity_peak_mw | model | 6 | 36 | 0 | 2854.370 (n=36) | 0.92 (n=36) | 0.18 (n=36) |
| electricity_peak_mw | model | 7 | 35 | 0 | 3216.370 (n=35) | 0.83 (n=35) | 0.09 (n=35) |
| electricity_peak_mw | persistence | 1 | 41 | 0 | 2770.244 (n=41) | 0.80 (n=41) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 40 | 0 | 3094.775 (n=40) | 0.88 (n=40) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 39 | 0 | 3327.154 (n=39) | 0.79 (n=39) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 38 | 0 | 3660.895 (n=38) | 0.74 (n=38) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 37 | 0 | 3195.649 (n=37) | 0.84 (n=37) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 36 | 0 | 3468.361 (n=36) | 0.92 (n=36) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 35 | 0 | 3542.914 (n=35) | 0.89 (n=35) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 41 | 0 | 3498.146 (n=41) | 0.90 (n=41) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 40 | 0 | 3546.000 (n=40) | 0.93 (n=40) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 39 | 0 | 3621.744 (n=39) | 0.90 (n=39) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 38 | 0 | 3299.237 (n=38) | 0.92 (n=38) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 37 | 0 | 3602.216 (n=37) | 0.89 (n=37) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 36 | 0 | 3524.167 (n=36) | 0.89 (n=36) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 35 | 0 | 4040.543 (n=35) | 0.89 (n=35) | - (n=0) |
| river_discharge_cfs | model | 1 | 34 | 1 | 193.191 (n=34) | 0.79 (n=34) | -0.48 (n=34) |
| river_discharge_cfs | model | 2 | 34 | 0 | 243.592 (n=34) | 0.65 (n=34) | -0.48 (n=34) |
| river_discharge_cfs | model | 3 | 32 | 1 | 268.327 (n=32) | 0.69 (n=32) | -0.47 (n=32) |
| river_discharge_cfs | model | 4 | 31 | 2 | 297.724 (n=31) | 0.68 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 5 | 31 | 2 | 325.378 (n=31) | 0.68 (n=31) | -0.52 (n=31) |
| river_discharge_cfs | model | 6 | 32 | 1 | 342.808 (n=32) | 0.66 (n=32) | -0.59 (n=32) |
| river_discharge_cfs | model | 7 | 31 | 1 | 314.827 (n=31) | 0.68 (n=31) | -0.44 (n=31) |
| river_discharge_cfs | persistence | 1 | 34 | 1 | 130.158 (n=34) | 0.79 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 34 | 0 | 164.714 (n=34) | 0.76 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 32 | 1 | 182.405 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 31 | 2 | 200.603 (n=31) | 0.71 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 31 | 2 | 213.764 (n=31) | 0.68 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 32 | 1 | 215.033 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 31 | 1 | 218.080 (n=31) | 0.81 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 34 | 1 | 178.389 (n=34) | 0.88 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 34 | 0 | 189.952 (n=34) | 0.79 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 32 | 1 | 204.317 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 31 | 2 | 206.618 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 31 | 2 | 215.089 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 32 | 1 | 226.942 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 31 | 1 | 225.051 (n=31) | 1.00 (n=31) | - (n=0) |
<!-- results:end -->
