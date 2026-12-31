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
| weather_tmax | model | 1 | 53 | 0 | 3.964 (n=53) | 0.58 (n=53) | 0.17 (n=53) |
| weather_tmax | model | 2 | 52 | 0 | 4.458 (n=52) | 0.56 (n=52) | 0.05 (n=52) |
| weather_tmax | model | 3 | 51 | 0 | 4.724 (n=51) | 0.45 (n=51) | 0.07 (n=51) |
| weather_tmax | model | 4 | 50 | 0 | 4.668 (n=50) | 0.52 (n=50) | 0.12 (n=50) |
| weather_tmax | model | 5 | 49 | 0 | 4.672 (n=49) | 0.47 (n=49) | 0.11 (n=49) |
| weather_tmax | model | 6 | 48 | 0 | 5.017 (n=48) | 0.42 (n=48) | -0.01 (n=48) |
| weather_tmax | model | 7 | 47 | 0 | 4.983 (n=47) | 0.49 (n=47) | -0.02 (n=47) |
| weather_tmax | persistence | 1 | 53 | 0 | 4.840 (n=53) | 0.36 (n=53) | - (n=0) |
| weather_tmax | persistence | 2 | 52 | 0 | 5.317 (n=52) | 0.37 (n=52) | - (n=0) |
| weather_tmax | persistence | 3 | 51 | 0 | 5.537 (n=51) | 0.45 (n=51) | - (n=0) |
| weather_tmax | persistence | 4 | 50 | 0 | 5.610 (n=50) | 0.52 (n=50) | - (n=0) |
| weather_tmax | persistence | 5 | 49 | 0 | 5.382 (n=49) | 0.47 (n=49) | - (n=0) |
| weather_tmax | persistence | 6 | 48 | 0 | 4.977 (n=48) | 0.58 (n=48) | - (n=0) |
| weather_tmax | persistence | 7 | 47 | 0 | 4.866 (n=47) | 0.62 (n=47) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 53 | 0 | 4.775 (n=53) | 0.68 (n=53) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 52 | 0 | 4.713 (n=52) | 0.67 (n=52) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 51 | 0 | 5.090 (n=51) | 0.61 (n=51) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 50 | 0 | 5.280 (n=50) | 0.60 (n=50) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 49 | 0 | 5.224 (n=49) | 0.59 (n=49) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 48 | 0 | 5.504 (n=48) | 0.52 (n=48) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 47 | 0 | 5.051 (n=47) | 0.55 (n=47) | - (n=0) |
| air_quality_aqi | model | 1 | 55 | 0 | 14.424 (n=55) | 0.73 (n=55) | 0.24 (n=55) |
| air_quality_aqi | model | 2 | 54 | 0 | 14.787 (n=54) | 0.69 (n=54) | 0.25 (n=54) |
| air_quality_aqi | model | 3 | 53 | 0 | 15.721 (n=53) | 0.70 (n=53) | 0.22 (n=53) |
| air_quality_aqi | model | 4 | 52 | 0 | 14.698 (n=52) | 0.67 (n=52) | 0.25 (n=52) |
| air_quality_aqi | model | 5 | 51 | 0 | 12.347 (n=51) | 0.76 (n=51) | 0.38 (n=51) |
| air_quality_aqi | model | 6 | 50 | 0 | 12.763 (n=50) | 0.80 (n=50) | 0.32 (n=50) |
| air_quality_aqi | model | 7 | 49 | 0 | 14.008 (n=49) | 0.73 (n=49) | 0.24 (n=49) |
| air_quality_aqi | persistence | 1 | 55 | 0 | 19.666 (n=55) | 0.58 (n=55) | - (n=0) |
| air_quality_aqi | persistence | 2 | 54 | 0 | 21.251 (n=54) | 0.63 (n=54) | - (n=0) |
| air_quality_aqi | persistence | 3 | 53 | 0 | 20.859 (n=53) | 0.64 (n=53) | - (n=0) |
| air_quality_aqi | persistence | 4 | 52 | 0 | 20.393 (n=52) | 0.69 (n=52) | - (n=0) |
| air_quality_aqi | persistence | 5 | 51 | 0 | 20.521 (n=51) | 0.67 (n=51) | - (n=0) |
| air_quality_aqi | persistence | 6 | 50 | 0 | 18.847 (n=50) | 0.72 (n=50) | - (n=0) |
| air_quality_aqi | persistence | 7 | 49 | 0 | 18.379 (n=49) | 0.71 (n=49) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 55 | 0 | 19.041 (n=55) | 0.73 (n=55) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 54 | 0 | 19.762 (n=54) | 0.70 (n=54) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 53 | 0 | 20.138 (n=53) | 0.70 (n=53) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 52 | 0 | 19.484 (n=52) | 0.69 (n=52) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 51 | 0 | 19.801 (n=51) | 0.71 (n=51) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 50 | 0 | 18.717 (n=50) | 0.70 (n=50) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 49 | 0 | 19.410 (n=49) | 0.55 (n=49) | - (n=0) |
| electricity_peak_mw | model | 1 | 52 | 0 | 2819.717 (n=52) | 0.85 (n=52) | 0.20 (n=52) |
| electricity_peak_mw | model | 2 | 51 | 0 | 2696.243 (n=51) | 0.84 (n=51) | 0.31 (n=51) |
| electricity_peak_mw | model | 3 | 50 | 0 | 3066.547 (n=50) | 0.84 (n=50) | 0.18 (n=50) |
| electricity_peak_mw | model | 4 | 49 | 0 | 2649.409 (n=49) | 0.86 (n=49) | 0.30 (n=49) |
| electricity_peak_mw | model | 5 | 48 | 0 | 2907.253 (n=48) | 0.81 (n=48) | 0.17 (n=48) |
| electricity_peak_mw | model | 6 | 47 | 0 | 3049.061 (n=47) | 0.89 (n=47) | 0.16 (n=47) |
| electricity_peak_mw | model | 7 | 46 | 0 | 3338.972 (n=46) | 0.83 (n=46) | 0.10 (n=46) |
| electricity_peak_mw | persistence | 1 | 52 | 0 | 3538.981 (n=52) | 0.71 (n=52) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 51 | 0 | 3895.843 (n=51) | 0.73 (n=51) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 50 | 0 | 3753.440 (n=50) | 0.76 (n=50) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 49 | 0 | 3825.673 (n=49) | 0.76 (n=49) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 48 | 0 | 3496.750 (n=48) | 0.83 (n=48) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 47 | 0 | 3649.596 (n=47) | 0.89 (n=47) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 46 | 0 | 3806.761 (n=46) | 0.87 (n=46) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 52 | 0 | 3902.981 (n=52) | 0.88 (n=52) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 51 | 0 | 3948.451 (n=51) | 0.90 (n=51) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 50 | 0 | 4015.580 (n=50) | 0.86 (n=50) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 49 | 0 | 3773.510 (n=49) | 0.88 (n=49) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 48 | 0 | 4016.938 (n=48) | 0.85 (n=48) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 47 | 0 | 3652.128 (n=47) | 0.87 (n=47) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 46 | 0 | 3727.304 (n=46) | 0.87 (n=46) | - (n=0) |
| river_discharge_cfs | model | 1 | 44 | 1 | 206.904 (n=44) | 0.80 (n=44) | -0.22 (n=44) |
| river_discharge_cfs | model | 2 | 44 | 0 | 250.281 (n=44) | 0.68 (n=44) | -0.12 (n=44) |
| river_discharge_cfs | model | 3 | 42 | 1 | 283.499 (n=42) | 0.69 (n=42) | -0.10 (n=42) |
| river_discharge_cfs | model | 4 | 40 | 2 | 301.358 (n=40) | 0.68 (n=40) | -0.14 (n=40) |
| river_discharge_cfs | model | 5 | 39 | 2 | 328.419 (n=39) | 0.67 (n=39) | -0.21 (n=39) |
| river_discharge_cfs | model | 6 | 39 | 1 | 355.044 (n=39) | 0.62 (n=39) | -0.35 (n=39) |
| river_discharge_cfs | model | 7 | 38 | 1 | 315.589 (n=38) | 0.68 (n=38) | -0.33 (n=38) |
| river_discharge_cfs | persistence | 1 | 44 | 1 | 169.147 (n=44) | 0.68 (n=44) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 44 | 0 | 222.916 (n=44) | 0.66 (n=44) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 42 | 1 | 257.879 (n=42) | 0.64 (n=42) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 40 | 2 | 267.349 (n=40) | 0.62 (n=40) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 39 | 2 | 271.763 (n=39) | 0.59 (n=39) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 39 | 1 | 262.055 (n=39) | 0.72 (n=39) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 38 | 1 | 236.655 (n=38) | 0.76 (n=38) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 44 | 1 | 248.249 (n=44) | 0.77 (n=44) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 44 | 0 | 255.635 (n=44) | 0.70 (n=44) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 42 | 1 | 270.689 (n=42) | 0.67 (n=42) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 40 | 2 | 264.652 (n=40) | 0.68 (n=40) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 39 | 2 | 276.272 (n=39) | 0.67 (n=39) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 39 | 1 | 286.354 (n=39) | 0.69 (n=39) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 38 | 1 | 262.879 (n=38) | 0.92 (n=38) | - (n=0) |
<!-- results:end -->
