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
| weather_tmax | model | 1 | 45 | 0 | 3.610 (n=45) | 0.60 (n=45) | 0.20 (n=45) |
| weather_tmax | model | 2 | 44 | 0 | 4.221 (n=44) | 0.55 (n=44) | 0.07 (n=44) |
| weather_tmax | model | 3 | 43 | 0 | 4.450 (n=43) | 0.44 (n=43) | 0.11 (n=43) |
| weather_tmax | model | 4 | 42 | 0 | 4.463 (n=42) | 0.52 (n=42) | 0.15 (n=42) |
| weather_tmax | model | 5 | 41 | 0 | 4.282 (n=41) | 0.49 (n=41) | 0.17 (n=41) |
| weather_tmax | model | 6 | 40 | 0 | 4.747 (n=40) | 0.38 (n=40) | 0.03 (n=40) |
| weather_tmax | model | 7 | 39 | 0 | 4.494 (n=39) | 0.51 (n=39) | 0.06 (n=39) |
| weather_tmax | persistence | 1 | 45 | 0 | 4.518 (n=45) | 0.33 (n=45) | - (n=0) |
| weather_tmax | persistence | 2 | 44 | 0 | 5.186 (n=44) | 0.36 (n=44) | - (n=0) |
| weather_tmax | persistence | 3 | 43 | 0 | 5.640 (n=43) | 0.44 (n=43) | - (n=0) |
| weather_tmax | persistence | 4 | 42 | 0 | 5.626 (n=42) | 0.45 (n=42) | - (n=0) |
| weather_tmax | persistence | 5 | 41 | 0 | 5.298 (n=41) | 0.49 (n=41) | - (n=0) |
| weather_tmax | persistence | 6 | 40 | 0 | 4.875 (n=40) | 0.60 (n=40) | - (n=0) |
| weather_tmax | persistence | 7 | 39 | 0 | 4.764 (n=39) | 0.64 (n=39) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 45 | 0 | 4.638 (n=45) | 0.71 (n=45) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 44 | 0 | 4.561 (n=44) | 0.70 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 43 | 0 | 5.005 (n=43) | 0.63 (n=43) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 42 | 0 | 5.229 (n=42) | 0.60 (n=42) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 41 | 0 | 5.161 (n=41) | 0.59 (n=41) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 40 | 0 | 5.590 (n=40) | 0.53 (n=40) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 39 | 0 | 4.985 (n=39) | 0.56 (n=39) | - (n=0) |
| air_quality_aqi | model | 1 | 47 | 0 | 15.114 (n=47) | 0.70 (n=47) | 0.20 (n=47) |
| air_quality_aqi | model | 2 | 46 | 0 | 14.779 (n=46) | 0.67 (n=46) | 0.25 (n=46) |
| air_quality_aqi | model | 3 | 45 | 0 | 15.556 (n=45) | 0.71 (n=45) | 0.23 (n=45) |
| air_quality_aqi | model | 4 | 44 | 0 | 14.836 (n=44) | 0.68 (n=44) | 0.24 (n=44) |
| air_quality_aqi | model | 5 | 43 | 0 | 13.377 (n=43) | 0.72 (n=43) | 0.32 (n=43) |
| air_quality_aqi | model | 6 | 42 | 0 | 12.925 (n=42) | 0.79 (n=42) | 0.30 (n=42) |
| air_quality_aqi | model | 7 | 41 | 0 | 14.595 (n=41) | 0.71 (n=41) | 0.17 (n=41) |
| air_quality_aqi | persistence | 1 | 47 | 0 | 19.909 (n=47) | 0.60 (n=47) | - (n=0) |
| air_quality_aqi | persistence | 2 | 46 | 0 | 20.740 (n=46) | 0.63 (n=46) | - (n=0) |
| air_quality_aqi | persistence | 3 | 45 | 0 | 20.923 (n=45) | 0.62 (n=45) | - (n=0) |
| air_quality_aqi | persistence | 4 | 44 | 0 | 20.726 (n=44) | 0.68 (n=44) | - (n=0) |
| air_quality_aqi | persistence | 5 | 43 | 0 | 20.894 (n=43) | 0.63 (n=43) | - (n=0) |
| air_quality_aqi | persistence | 6 | 42 | 0 | 18.493 (n=42) | 0.71 (n=42) | - (n=0) |
| air_quality_aqi | persistence | 7 | 41 | 0 | 17.545 (n=41) | 0.68 (n=41) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 47 | 0 | 18.883 (n=47) | 0.72 (n=47) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 46 | 0 | 19.725 (n=46) | 0.70 (n=46) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 45 | 0 | 20.167 (n=45) | 0.69 (n=45) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 44 | 0 | 19.394 (n=44) | 0.68 (n=44) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 43 | 0 | 19.769 (n=43) | 0.70 (n=43) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 42 | 0 | 18.349 (n=42) | 0.69 (n=42) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 41 | 0 | 19.052 (n=41) | 0.56 (n=41) | - (n=0) |
| electricity_peak_mw | model | 1 | 44 | 0 | 2521.868 (n=44) | 0.84 (n=44) | 0.13 (n=44) |
| electricity_peak_mw | model | 2 | 43 | 0 | 2389.007 (n=43) | 0.88 (n=43) | 0.28 (n=43) |
| electricity_peak_mw | model | 3 | 42 | 0 | 2916.769 (n=42) | 0.86 (n=42) | 0.18 (n=42) |
| electricity_peak_mw | model | 4 | 41 | 0 | 2509.241 (n=41) | 0.88 (n=41) | 0.28 (n=41) |
| electricity_peak_mw | model | 5 | 40 | 0 | 2651.219 (n=40) | 0.85 (n=40) | 0.24 (n=40) |
| electricity_peak_mw | model | 6 | 39 | 0 | 2834.574 (n=39) | 0.92 (n=39) | 0.17 (n=39) |
| electricity_peak_mw | model | 7 | 38 | 0 | 3191.102 (n=38) | 0.84 (n=38) | 0.09 (n=38) |
| electricity_peak_mw | persistence | 1 | 44 | 0 | 2895.364 (n=44) | 0.80 (n=44) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 43 | 0 | 3330.395 (n=43) | 0.81 (n=43) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 42 | 0 | 3536.762 (n=42) | 0.79 (n=42) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 41 | 0 | 3896.659 (n=41) | 0.73 (n=41) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 40 | 0 | 3480.000 (n=40) | 0.82 (n=40) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 39 | 0 | 3399.128 (n=39) | 0.92 (n=39) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 38 | 0 | 3521.947 (n=38) | 0.89 (n=38) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 44 | 0 | 3643.227 (n=44) | 0.91 (n=44) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 43 | 0 | 3691.116 (n=43) | 0.93 (n=43) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 42 | 0 | 3764.905 (n=42) | 0.88 (n=42) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 41 | 0 | 3469.488 (n=41) | 0.90 (n=41) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 40 | 0 | 3754.000 (n=40) | 0.88 (n=40) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 39 | 0 | 3462.872 (n=39) | 0.90 (n=39) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 38 | 0 | 3784.526 (n=38) | 0.89 (n=38) | - (n=0) |
| river_discharge_cfs | model | 1 | 36 | 1 | 202.793 (n=36) | 0.78 (n=36) | -0.52 (n=36) |
| river_discharge_cfs | model | 2 | 36 | 0 | 248.363 (n=36) | 0.67 (n=36) | -0.44 (n=36) |
| river_discharge_cfs | model | 3 | 34 | 1 | 269.652 (n=34) | 0.71 (n=34) | -0.43 (n=34) |
| river_discharge_cfs | model | 4 | 33 | 2 | 291.966 (n=33) | 0.70 (n=33) | -0.49 (n=33) |
| river_discharge_cfs | model | 5 | 32 | 2 | 315.588 (n=32) | 0.69 (n=32) | -0.52 (n=32) |
| river_discharge_cfs | model | 6 | 32 | 1 | 342.808 (n=32) | 0.66 (n=32) | -0.59 (n=32) |
| river_discharge_cfs | model | 7 | 32 | 1 | 317.442 (n=32) | 0.69 (n=32) | -0.50 (n=32) |
| river_discharge_cfs | persistence | 1 | 36 | 1 | 133.042 (n=36) | 0.78 (n=36) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 36 | 0 | 172.071 (n=36) | 0.75 (n=36) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 34 | 1 | 187.991 (n=34) | 0.74 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 33 | 2 | 196.569 (n=33) | 0.73 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 32 | 2 | 208.269 (n=32) | 0.69 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 32 | 1 | 215.033 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 32 | 1 | 211.539 (n=32) | 0.81 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 36 | 1 | 171.731 (n=36) | 0.89 (n=36) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 36 | 0 | 180.759 (n=36) | 0.81 (n=36) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 34 | 1 | 194.951 (n=34) | 0.76 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 33 | 2 | 197.645 (n=33) | 0.76 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 32 | 2 | 209.553 (n=32) | 0.75 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 32 | 1 | 226.942 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 32 | 1 | 226.302 (n=32) | 1.00 (n=32) | - (n=0) |
<!-- results:end -->
