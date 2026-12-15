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
| weather_tmax | model | 1 | 37 | 0 | 3.549 (n=37) | 0.57 (n=37) | 0.23 (n=37) |
| weather_tmax | model | 2 | 36 | 0 | 4.137 (n=36) | 0.53 (n=36) | 0.10 (n=36) |
| weather_tmax | model | 3 | 35 | 0 | 4.173 (n=35) | 0.46 (n=35) | 0.19 (n=35) |
| weather_tmax | model | 4 | 34 | 0 | 4.258 (n=34) | 0.53 (n=34) | 0.22 (n=34) |
| weather_tmax | model | 5 | 34 | 0 | 3.925 (n=34) | 0.50 (n=34) | 0.27 (n=34) |
| weather_tmax | model | 6 | 33 | 0 | 4.265 (n=33) | 0.42 (n=33) | 0.17 (n=33) |
| weather_tmax | model | 7 | 32 | 0 | 3.852 (n=32) | 0.59 (n=32) | 0.10 (n=32) |
| weather_tmax | persistence | 1 | 37 | 0 | 4.603 (n=37) | 0.32 (n=37) | - (n=0) |
| weather_tmax | persistence | 2 | 36 | 0 | 5.528 (n=36) | 0.31 (n=36) | - (n=0) |
| weather_tmax | persistence | 3 | 35 | 0 | 6.080 (n=35) | 0.37 (n=35) | - (n=0) |
| weather_tmax | persistence | 4 | 34 | 0 | 6.215 (n=34) | 0.32 (n=34) | - (n=0) |
| weather_tmax | persistence | 5 | 34 | 0 | 5.585 (n=34) | 0.44 (n=34) | - (n=0) |
| weather_tmax | persistence | 6 | 33 | 0 | 5.112 (n=33) | 0.58 (n=33) | - (n=0) |
| weather_tmax | persistence | 7 | 32 | 0 | 5.081 (n=32) | 0.59 (n=32) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 37 | 0 | 4.703 (n=37) | 0.68 (n=37) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 36 | 0 | 4.611 (n=36) | 0.67 (n=36) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 35 | 0 | 5.157 (n=35) | 0.57 (n=35) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 34 | 0 | 5.435 (n=34) | 0.53 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 34 | 0 | 5.391 (n=34) | 0.56 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 33 | 0 | 5.112 (n=33) | 0.58 (n=33) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 32 | 0 | 4.256 (n=32) | 0.66 (n=32) | - (n=0) |
| air_quality_aqi | model | 1 | 39 | 0 | 13.498 (n=39) | 0.72 (n=39) | 0.24 (n=39) |
| air_quality_aqi | model | 2 | 38 | 0 | 14.023 (n=38) | 0.66 (n=38) | 0.25 (n=38) |
| air_quality_aqi | model | 3 | 37 | 0 | 14.707 (n=37) | 0.70 (n=37) | 0.24 (n=37) |
| air_quality_aqi | model | 4 | 36 | 0 | 13.822 (n=36) | 0.64 (n=36) | 0.24 (n=36) |
| air_quality_aqi | model | 5 | 36 | 0 | 12.400 (n=36) | 0.72 (n=36) | 0.32 (n=36) |
| air_quality_aqi | model | 6 | 35 | 0 | 11.306 (n=35) | 0.77 (n=35) | 0.36 (n=35) |
| air_quality_aqi | model | 7 | 34 | 0 | 13.112 (n=34) | 0.71 (n=34) | 0.27 (n=34) |
| air_quality_aqi | persistence | 1 | 39 | 0 | 18.538 (n=39) | 0.59 (n=39) | - (n=0) |
| air_quality_aqi | persistence | 2 | 38 | 0 | 19.825 (n=38) | 0.63 (n=38) | - (n=0) |
| air_quality_aqi | persistence | 3 | 37 | 0 | 19.438 (n=37) | 0.65 (n=37) | - (n=0) |
| air_quality_aqi | persistence | 4 | 36 | 0 | 18.850 (n=36) | 0.69 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 5 | 36 | 0 | 19.207 (n=36) | 0.64 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 6 | 35 | 0 | 17.603 (n=35) | 0.71 (n=35) | - (n=0) |
| air_quality_aqi | persistence | 7 | 34 | 0 | 18.083 (n=34) | 0.65 (n=34) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 39 | 0 | 17.762 (n=39) | 0.72 (n=39) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 38 | 0 | 18.753 (n=38) | 0.68 (n=38) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 37 | 0 | 19.264 (n=37) | 0.68 (n=37) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 36 | 0 | 18.295 (n=36) | 0.67 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 36 | 0 | 18.232 (n=36) | 0.69 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 35 | 0 | 17.603 (n=35) | 0.71 (n=35) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 34 | 0 | 18.112 (n=34) | 0.59 (n=34) | - (n=0) |
| electricity_peak_mw | model | 1 | 36 | 0 | 2341.435 (n=36) | 0.86 (n=36) | 0.09 (n=36) |
| electricity_peak_mw | model | 2 | 35 | 0 | 2215.886 (n=35) | 0.86 (n=35) | 0.23 (n=35) |
| electricity_peak_mw | model | 3 | 34 | 0 | 2626.966 (n=34) | 0.88 (n=34) | 0.15 (n=34) |
| electricity_peak_mw | model | 4 | 33 | 0 | 1953.747 (n=33) | 0.94 (n=33) | 0.36 (n=33) |
| electricity_peak_mw | model | 5 | 33 | 0 | 2157.903 (n=33) | 0.88 (n=33) | 0.28 (n=33) |
| electricity_peak_mw | model | 6 | 32 | 0 | 2592.139 (n=32) | 0.94 (n=32) | 0.21 (n=32) |
| electricity_peak_mw | model | 7 | 31 | 0 | 2939.198 (n=31) | 0.87 (n=31) | 0.09 (n=31) |
| electricity_peak_mw | persistence | 1 | 36 | 0 | 2574.083 (n=36) | 0.81 (n=36) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 35 | 0 | 2889.743 (n=35) | 0.91 (n=35) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 34 | 0 | 3082.559 (n=34) | 0.85 (n=34) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 33 | 0 | 3364.576 (n=33) | 0.79 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 33 | 0 | 3013.152 (n=33) | 0.88 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 32 | 0 | 3294.906 (n=32) | 0.94 (n=32) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 31 | 0 | 3232.839 (n=31) | 0.97 (n=31) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 36 | 0 | 3300.833 (n=36) | 0.94 (n=36) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 35 | 0 | 3349.886 (n=35) | 0.97 (n=35) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 34 | 0 | 3431.000 (n=34) | 0.94 (n=34) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 33 | 0 | 3053.848 (n=33) | 0.97 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 33 | 0 | 3469.000 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 32 | 0 | 3294.906 (n=32) | 0.94 (n=32) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 31 | 0 | 4047.710 (n=31) | 0.94 (n=31) | - (n=0) |
| river_discharge_cfs | model | 1 | 33 | 0 | 191.084 (n=33) | 0.79 (n=33) | -0.53 (n=33) |
| river_discharge_cfs | model | 2 | 32 | 0 | 245.136 (n=32) | 0.62 (n=32) | -0.58 (n=32) |
| river_discharge_cfs | model | 3 | 31 | 0 | 268.190 (n=31) | 0.68 (n=31) | -0.50 (n=31) |
| river_discharge_cfs | model | 4 | 31 | 0 | 297.724 (n=31) | 0.68 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 5 | 31 | 0 | 325.378 (n=31) | 0.68 (n=31) | -0.52 (n=31) |
| river_discharge_cfs | model | 6 | 30 | 0 | 336.556 (n=30) | 0.67 (n=30) | -0.51 (n=30) |
| river_discharge_cfs | model | 7 | 29 | 0 | 304.514 (n=29) | 0.69 (n=29) | -0.42 (n=29) |
| river_discharge_cfs | persistence | 1 | 33 | 0 | 124.781 (n=33) | 0.82 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 32 | 0 | 155.527 (n=32) | 0.81 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 31 | 0 | 178.499 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 31 | 0 | 200.603 (n=31) | 0.71 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 31 | 0 | 213.764 (n=31) | 0.68 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 30 | 0 | 222.363 (n=30) | 0.77 (n=30) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 29 | 0 | 232.066 (n=29) | 0.79 (n=29) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 33 | 0 | 182.677 (n=33) | 0.88 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 32 | 0 | 194.362 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 31 | 0 | 204.394 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 31 | 0 | 206.618 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 31 | 0 | 215.089 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 30 | 0 | 222.363 (n=30) | 0.77 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 29 | 0 | 214.426 (n=29) | 1.00 (n=29) | - (n=0) |
<!-- results:end -->
