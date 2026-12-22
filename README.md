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
| weather_tmax | model | 1 | 44 | 0 | 3.587 (n=44) | 0.61 (n=44) | 0.21 (n=44) |
| weather_tmax | model | 2 | 43 | 0 | 4.236 (n=43) | 0.56 (n=43) | 0.05 (n=43) |
| weather_tmax | model | 3 | 42 | 0 | 4.477 (n=42) | 0.43 (n=42) | 0.09 (n=42) |
| weather_tmax | model | 4 | 41 | 0 | 4.565 (n=41) | 0.51 (n=41) | 0.11 (n=41) |
| weather_tmax | model | 5 | 40 | 0 | 4.177 (n=40) | 0.50 (n=40) | 0.17 (n=40) |
| weather_tmax | model | 6 | 39 | 0 | 4.650 (n=39) | 0.38 (n=39) | 0.02 (n=39) |
| weather_tmax | model | 7 | 38 | 0 | 4.420 (n=38) | 0.53 (n=38) | 0.09 (n=38) |
| weather_tmax | persistence | 1 | 44 | 0 | 4.523 (n=44) | 0.34 (n=44) | - (n=0) |
| weather_tmax | persistence | 2 | 43 | 0 | 5.205 (n=43) | 0.37 (n=43) | - (n=0) |
| weather_tmax | persistence | 3 | 42 | 0 | 5.655 (n=42) | 0.45 (n=42) | - (n=0) |
| weather_tmax | persistence | 4 | 41 | 0 | 5.673 (n=41) | 0.44 (n=41) | - (n=0) |
| weather_tmax | persistence | 5 | 40 | 0 | 5.200 (n=40) | 0.50 (n=40) | - (n=0) |
| weather_tmax | persistence | 6 | 39 | 0 | 4.764 (n=39) | 0.62 (n=39) | - (n=0) |
| weather_tmax | persistence | 7 | 38 | 0 | 4.845 (n=38) | 0.63 (n=38) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 44 | 0 | 4.527 (n=44) | 0.73 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 43 | 0 | 4.447 (n=43) | 0.72 (n=43) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 42 | 0 | 4.898 (n=42) | 0.64 (n=42) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 41 | 0 | 5.124 (n=41) | 0.61 (n=41) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 40 | 0 | 5.060 (n=40) | 0.60 (n=40) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 39 | 0 | 5.497 (n=39) | 0.54 (n=39) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 38 | 0 | 4.968 (n=38) | 0.58 (n=38) | - (n=0) |
| air_quality_aqi | model | 1 | 46 | 0 | 14.496 (n=46) | 0.72 (n=46) | 0.23 (n=46) |
| air_quality_aqi | model | 2 | 45 | 0 | 15.053 (n=45) | 0.67 (n=45) | 0.24 (n=45) |
| air_quality_aqi | model | 3 | 44 | 0 | 15.855 (n=44) | 0.70 (n=44) | 0.21 (n=44) |
| air_quality_aqi | model | 4 | 43 | 0 | 15.002 (n=43) | 0.67 (n=43) | 0.23 (n=43) |
| air_quality_aqi | model | 5 | 42 | 0 | 13.520 (n=42) | 0.71 (n=42) | 0.32 (n=42) |
| air_quality_aqi | model | 6 | 41 | 0 | 13.062 (n=41) | 0.78 (n=41) | 0.29 (n=41) |
| air_quality_aqi | model | 7 | 40 | 0 | 14.673 (n=40) | 0.70 (n=40) | 0.18 (n=40) |
| air_quality_aqi | persistence | 1 | 46 | 0 | 18.934 (n=46) | 0.61 (n=46) | - (n=0) |
| air_quality_aqi | persistence | 2 | 45 | 0 | 21.018 (n=45) | 0.62 (n=45) | - (n=0) |
| air_quality_aqi | persistence | 3 | 44 | 0 | 21.258 (n=44) | 0.61 (n=44) | - (n=0) |
| air_quality_aqi | persistence | 4 | 43 | 0 | 21.065 (n=43) | 0.67 (n=43) | - (n=0) |
| air_quality_aqi | persistence | 5 | 42 | 0 | 20.916 (n=42) | 0.62 (n=42) | - (n=0) |
| air_quality_aqi | persistence | 6 | 41 | 0 | 18.452 (n=41) | 0.71 (n=41) | - (n=0) |
| air_quality_aqi | persistence | 7 | 40 | 0 | 17.829 (n=40) | 0.68 (n=40) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 46 | 0 | 18.859 (n=46) | 0.72 (n=46) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 45 | 0 | 19.720 (n=45) | 0.69 (n=45) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 44 | 0 | 20.172 (n=44) | 0.68 (n=44) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 43 | 0 | 19.381 (n=43) | 0.67 (n=43) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 42 | 0 | 19.764 (n=42) | 0.69 (n=42) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 41 | 0 | 18.304 (n=41) | 0.68 (n=41) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 40 | 0 | 19.056 (n=40) | 0.57 (n=40) | - (n=0) |
| electricity_peak_mw | model | 1 | 43 | 0 | 2479.516 (n=43) | 0.84 (n=43) | 0.14 (n=43) |
| electricity_peak_mw | model | 2 | 42 | 0 | 2366.238 (n=42) | 0.88 (n=42) | 0.27 (n=42) |
| electricity_peak_mw | model | 3 | 41 | 0 | 2951.529 (n=41) | 0.85 (n=41) | 0.16 (n=41) |
| electricity_peak_mw | model | 4 | 40 | 0 | 2485.547 (n=40) | 0.88 (n=40) | 0.27 (n=40) |
| electricity_peak_mw | model | 5 | 39 | 0 | 2640.931 (n=39) | 0.85 (n=39) | 0.22 (n=39) |
| electricity_peak_mw | model | 6 | 38 | 0 | 2847.886 (n=38) | 0.92 (n=38) | 0.14 (n=38) |
| electricity_peak_mw | model | 7 | 37 | 0 | 3217.526 (n=37) | 0.84 (n=37) | 0.10 (n=37) |
| electricity_peak_mw | persistence | 1 | 43 | 0 | 2870.651 (n=43) | 0.79 (n=43) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 42 | 0 | 3238.476 (n=42) | 0.83 (n=42) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 41 | 0 | 3508.488 (n=41) | 0.78 (n=41) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 40 | 0 | 3755.125 (n=40) | 0.75 (n=40) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 39 | 0 | 3401.026 (n=39) | 0.82 (n=39) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 38 | 0 | 3315.947 (n=38) | 0.92 (n=38) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 37 | 0 | 3564.324 (n=37) | 0.89 (n=37) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 43 | 0 | 3575.395 (n=43) | 0.91 (n=43) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 42 | 0 | 3622.810 (n=42) | 0.93 (n=42) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 41 | 0 | 3696.732 (n=41) | 0.88 (n=41) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 40 | 0 | 3392.225 (n=40) | 0.90 (n=40) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 39 | 0 | 3682.051 (n=39) | 0.87 (n=39) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 38 | 0 | 3381.368 (n=38) | 0.89 (n=38) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 37 | 0 | 3865.973 (n=37) | 0.89 (n=37) | - (n=0) |
| river_discharge_cfs | model | 1 | 35 | 1 | 195.415 (n=35) | 0.80 (n=35) | -0.52 (n=35) |
| river_discharge_cfs | model | 2 | 35 | 0 | 245.151 (n=35) | 0.66 (n=35) | -0.45 (n=35) |
| river_discharge_cfs | model | 3 | 34 | 1 | 269.652 (n=34) | 0.71 (n=34) | -0.43 (n=34) |
| river_discharge_cfs | model | 4 | 32 | 2 | 298.857 (n=32) | 0.69 (n=32) | -0.48 (n=32) |
| river_discharge_cfs | model | 5 | 31 | 2 | 325.378 (n=31) | 0.68 (n=31) | -0.52 (n=31) |
| river_discharge_cfs | model | 6 | 32 | 1 | 342.808 (n=32) | 0.66 (n=32) | -0.59 (n=32) |
| river_discharge_cfs | model | 7 | 32 | 1 | 317.442 (n=32) | 0.69 (n=32) | -0.50 (n=32) |
| river_discharge_cfs | persistence | 1 | 35 | 1 | 128.652 (n=35) | 0.80 (n=35) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 35 | 0 | 169.283 (n=35) | 0.74 (n=35) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 34 | 1 | 187.991 (n=34) | 0.74 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 32 | 2 | 201.526 (n=32) | 0.72 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 31 | 2 | 213.764 (n=31) | 0.68 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 32 | 1 | 215.033 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 32 | 1 | 211.539 (n=32) | 0.81 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 35 | 1 | 175.554 (n=35) | 0.89 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 35 | 0 | 184.839 (n=35) | 0.80 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 34 | 1 | 194.951 (n=34) | 0.76 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 32 | 2 | 202.636 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 31 | 2 | 215.089 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 32 | 1 | 226.942 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 32 | 1 | 226.302 (n=32) | 1.00 (n=32) | - (n=0) |
<!-- results:end -->
