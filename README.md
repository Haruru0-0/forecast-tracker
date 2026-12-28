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
| weather_tmax | model | 1 | 50 | 0 | 3.961 (n=50) | 0.56 (n=50) | 0.17 (n=50) |
| weather_tmax | model | 2 | 49 | 0 | 4.554 (n=49) | 0.53 (n=49) | 0.03 (n=49) |
| weather_tmax | model | 3 | 48 | 0 | 4.646 (n=48) | 0.44 (n=48) | 0.09 (n=48) |
| weather_tmax | model | 4 | 47 | 0 | 4.651 (n=47) | 0.51 (n=47) | 0.12 (n=47) |
| weather_tmax | model | 5 | 46 | 0 | 4.543 (n=46) | 0.48 (n=46) | 0.13 (n=46) |
| weather_tmax | model | 6 | 45 | 0 | 5.020 (n=45) | 0.38 (n=45) | 0.00 (n=45) |
| weather_tmax | model | 7 | 44 | 0 | 4.939 (n=44) | 0.48 (n=44) | 0.03 (n=44) |
| weather_tmax | persistence | 1 | 50 | 0 | 4.980 (n=50) | 0.32 (n=50) | - (n=0) |
| weather_tmax | persistence | 2 | 49 | 0 | 5.343 (n=49) | 0.35 (n=49) | - (n=0) |
| weather_tmax | persistence | 3 | 48 | 0 | 5.606 (n=48) | 0.44 (n=48) | - (n=0) |
| weather_tmax | persistence | 4 | 47 | 0 | 5.564 (n=47) | 0.49 (n=47) | - (n=0) |
| weather_tmax | persistence | 5 | 46 | 0 | 5.346 (n=46) | 0.46 (n=46) | - (n=0) |
| weather_tmax | persistence | 6 | 45 | 0 | 5.033 (n=45) | 0.58 (n=45) | - (n=0) |
| weather_tmax | persistence | 7 | 44 | 0 | 5.082 (n=44) | 0.59 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 50 | 0 | 4.756 (n=50) | 0.68 (n=50) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 49 | 0 | 4.690 (n=49) | 0.67 (n=49) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 48 | 0 | 5.090 (n=48) | 0.60 (n=48) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 47 | 0 | 5.291 (n=47) | 0.60 (n=47) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 46 | 0 | 5.233 (n=46) | 0.59 (n=46) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 45 | 0 | 5.596 (n=45) | 0.51 (n=45) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 44 | 0 | 5.150 (n=44) | 0.55 (n=44) | - (n=0) |
| air_quality_aqi | model | 1 | 52 | 0 | 14.658 (n=52) | 0.71 (n=52) | 0.23 (n=52) |
| air_quality_aqi | model | 2 | 51 | 0 | 15.222 (n=51) | 0.67 (n=51) | 0.24 (n=51) |
| air_quality_aqi | model | 3 | 50 | 0 | 15.923 (n=50) | 0.68 (n=50) | 0.22 (n=50) |
| air_quality_aqi | model | 4 | 49 | 0 | 14.832 (n=49) | 0.67 (n=49) | 0.24 (n=49) |
| air_quality_aqi | model | 5 | 48 | 0 | 12.716 (n=48) | 0.75 (n=48) | 0.36 (n=48) |
| air_quality_aqi | model | 6 | 47 | 0 | 13.149 (n=47) | 0.79 (n=47) | 0.30 (n=47) |
| air_quality_aqi | model | 7 | 46 | 0 | 14.077 (n=46) | 0.74 (n=46) | 0.18 (n=46) |
| air_quality_aqi | persistence | 1 | 52 | 0 | 19.661 (n=52) | 0.60 (n=52) | - (n=0) |
| air_quality_aqi | persistence | 2 | 51 | 0 | 21.712 (n=51) | 0.61 (n=51) | - (n=0) |
| air_quality_aqi | persistence | 3 | 50 | 0 | 21.800 (n=50) | 0.62 (n=50) | - (n=0) |
| air_quality_aqi | persistence | 4 | 49 | 0 | 20.744 (n=49) | 0.69 (n=49) | - (n=0) |
| air_quality_aqi | persistence | 5 | 48 | 0 | 20.849 (n=48) | 0.65 (n=48) | - (n=0) |
| air_quality_aqi | persistence | 6 | 47 | 0 | 18.941 (n=47) | 0.72 (n=47) | - (n=0) |
| air_quality_aqi | persistence | 7 | 46 | 0 | 17.199 (n=46) | 0.72 (n=46) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 52 | 0 | 19.137 (n=52) | 0.73 (n=52) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 51 | 0 | 19.902 (n=51) | 0.71 (n=51) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 50 | 0 | 20.304 (n=50) | 0.70 (n=50) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 49 | 0 | 19.613 (n=49) | 0.69 (n=49) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 48 | 0 | 19.953 (n=48) | 0.71 (n=48) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 47 | 0 | 18.803 (n=47) | 0.70 (n=47) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 46 | 0 | 19.535 (n=46) | 0.54 (n=46) | - (n=0) |
| electricity_peak_mw | model | 1 | 49 | 0 | 2773.603 (n=49) | 0.84 (n=49) | 0.14 (n=49) |
| electricity_peak_mw | model | 2 | 48 | 0 | 2688.226 (n=48) | 0.83 (n=48) | 0.28 (n=48) |
| electricity_peak_mw | model | 3 | 47 | 0 | 3107.279 (n=47) | 0.83 (n=47) | 0.18 (n=47) |
| electricity_peak_mw | model | 4 | 46 | 0 | 2665.603 (n=46) | 0.85 (n=46) | 0.27 (n=46) |
| electricity_peak_mw | model | 5 | 45 | 0 | 2848.813 (n=45) | 0.82 (n=45) | 0.19 (n=45) |
| electricity_peak_mw | model | 6 | 44 | 0 | 3033.827 (n=44) | 0.89 (n=44) | 0.13 (n=44) |
| electricity_peak_mw | model | 7 | 43 | 0 | 3371.626 (n=43) | 0.81 (n=43) | 0.05 (n=43) |
| electricity_peak_mw | persistence | 1 | 49 | 0 | 3228.490 (n=49) | 0.76 (n=49) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 48 | 0 | 3748.667 (n=48) | 0.75 (n=48) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 47 | 0 | 3808.787 (n=47) | 0.74 (n=47) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 46 | 0 | 3976.913 (n=46) | 0.74 (n=46) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 45 | 0 | 3513.267 (n=45) | 0.84 (n=45) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 44 | 0 | 3501.636 (n=44) | 0.93 (n=44) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 43 | 0 | 3567.209 (n=43) | 0.91 (n=43) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 49 | 0 | 3785.633 (n=49) | 0.92 (n=49) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 48 | 0 | 3831.500 (n=48) | 0.94 (n=48) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 47 | 0 | 3900.426 (n=47) | 0.89 (n=47) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 46 | 0 | 3640.065 (n=46) | 0.91 (n=46) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 45 | 0 | 3896.756 (n=45) | 0.89 (n=45) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 44 | 0 | 3504.341 (n=44) | 0.91 (n=44) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 43 | 0 | 3826.023 (n=43) | 0.86 (n=43) | - (n=0) |
| river_discharge_cfs | model | 1 | 41 | 1 | 211.285 (n=41) | 0.78 (n=41) | -0.39 (n=41) |
| river_discharge_cfs | model | 2 | 41 | 0 | 254.261 (n=41) | 0.68 (n=41) | -0.28 (n=41) |
| river_discharge_cfs | model | 3 | 39 | 1 | 292.399 (n=39) | 0.67 (n=39) | -0.25 (n=39) |
| river_discharge_cfs | model | 4 | 37 | 2 | 316.881 (n=37) | 0.65 (n=37) | -0.30 (n=37) |
| river_discharge_cfs | model | 5 | 36 | 2 | 338.526 (n=36) | 0.64 (n=36) | -0.32 (n=36) |
| river_discharge_cfs | model | 6 | 36 | 1 | 357.320 (n=36) | 0.61 (n=36) | -0.42 (n=36) |
| river_discharge_cfs | model | 7 | 35 | 1 | 326.992 (n=35) | 0.66 (n=35) | -0.38 (n=35) |
| river_discharge_cfs | persistence | 1 | 41 | 1 | 151.801 (n=41) | 0.73 (n=41) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 41 | 0 | 199.288 (n=41) | 0.71 (n=41) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 39 | 1 | 234.229 (n=39) | 0.67 (n=39) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 37 | 2 | 243.834 (n=37) | 0.68 (n=37) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 36 | 2 | 255.759 (n=36) | 0.61 (n=36) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 36 | 1 | 251.186 (n=36) | 0.72 (n=36) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 35 | 1 | 236.399 (n=35) | 0.77 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 41 | 1 | 237.696 (n=41) | 0.78 (n=41) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 41 | 0 | 245.622 (n=41) | 0.71 (n=41) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 39 | 1 | 261.321 (n=39) | 0.67 (n=39) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 37 | 2 | 254.287 (n=37) | 0.68 (n=37) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 36 | 2 | 266.588 (n=36) | 0.67 (n=36) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 36 | 1 | 277.510 (n=36) | 0.69 (n=36) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 35 | 1 | 267.763 (n=35) | 0.91 (n=35) | - (n=0) |
<!-- results:end -->
