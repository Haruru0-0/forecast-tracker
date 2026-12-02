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
| weather_tmax | model | 1 | 26 | 0 | 3.773 (n=26) | 0.54 (n=26) | 0.05 (n=26) |
| weather_tmax | model | 2 | 25 | 0 | 4.559 (n=25) | 0.48 (n=25) | -0.17 (n=25) |
| weather_tmax | model | 3 | 24 | 0 | 4.541 (n=24) | 0.38 (n=24) | -0.04 (n=24) |
| weather_tmax | model | 4 | 23 | 0 | 4.527 (n=23) | 0.48 (n=23) | -0.04 (n=23) |
| weather_tmax | model | 5 | 22 | 0 | 4.183 (n=22) | 0.41 (n=22) | 0.02 (n=22) |
| weather_tmax | model | 6 | 21 | 0 | 4.528 (n=21) | 0.33 (n=21) | -0.25 (n=21) |
| weather_tmax | model | 7 | 20 | 0 | 4.451 (n=20) | 0.45 (n=20) | -0.29 (n=20) |
| weather_tmax | persistence | 1 | 26 | 0 | 4.531 (n=26) | 0.27 (n=26) | - (n=0) |
| weather_tmax | persistence | 2 | 25 | 0 | 5.152 (n=25) | 0.28 (n=25) | - (n=0) |
| weather_tmax | persistence | 3 | 24 | 0 | 5.792 (n=24) | 0.33 (n=24) | - (n=0) |
| weather_tmax | persistence | 4 | 23 | 0 | 5.404 (n=23) | 0.39 (n=23) | - (n=0) |
| weather_tmax | persistence | 5 | 22 | 0 | 4.273 (n=22) | 0.64 (n=22) | - (n=0) |
| weather_tmax | persistence | 6 | 21 | 0 | 3.629 (n=21) | 0.76 (n=21) | - (n=0) |
| weather_tmax | persistence | 7 | 20 | 0 | 3.460 (n=20) | 0.75 (n=20) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 26 | 0 | 3.977 (n=26) | 0.77 (n=26) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 25 | 0 | 3.892 (n=25) | 0.76 (n=25) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 24 | 0 | 4.375 (n=24) | 0.67 (n=24) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 23 | 0 | 4.365 (n=23) | 0.65 (n=23) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 22 | 0 | 4.409 (n=22) | 0.68 (n=22) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 21 | 0 | 3.629 (n=21) | 0.76 (n=21) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 20 | 0 | 5.660 (n=20) | 0.50 (n=20) | - (n=0) |
| air_quality_aqi | model | 1 | 28 | 0 | 13.553 (n=28) | 0.71 (n=28) | 0.27 (n=28) |
| air_quality_aqi | model | 2 | 27 | 0 | 13.982 (n=27) | 0.59 (n=27) | 0.32 (n=27) |
| air_quality_aqi | model | 3 | 26 | 0 | 14.737 (n=26) | 0.65 (n=26) | 0.29 (n=26) |
| air_quality_aqi | model | 4 | 25 | 0 | 13.700 (n=25) | 0.60 (n=25) | 0.28 (n=25) |
| air_quality_aqi | model | 5 | 24 | 0 | 11.638 (n=24) | 0.71 (n=24) | 0.44 (n=24) |
| air_quality_aqi | model | 6 | 23 | 0 | 10.291 (n=23) | 0.74 (n=23) | 0.50 (n=23) |
| air_quality_aqi | model | 7 | 22 | 0 | 13.039 (n=22) | 0.68 (n=22) | 0.23 (n=22) |
| air_quality_aqi | persistence | 1 | 28 | 0 | 18.676 (n=28) | 0.54 (n=28) | - (n=0) |
| air_quality_aqi | persistence | 2 | 27 | 0 | 20.487 (n=27) | 0.59 (n=27) | - (n=0) |
| air_quality_aqi | persistence | 3 | 26 | 0 | 20.820 (n=26) | 0.58 (n=26) | - (n=0) |
| air_quality_aqi | persistence | 4 | 25 | 0 | 19.146 (n=25) | 0.68 (n=25) | - (n=0) |
| air_quality_aqi | persistence | 5 | 24 | 0 | 20.768 (n=24) | 0.58 (n=24) | - (n=0) |
| air_quality_aqi | persistence | 6 | 23 | 0 | 20.686 (n=23) | 0.65 (n=23) | - (n=0) |
| air_quality_aqi | persistence | 7 | 22 | 0 | 22.234 (n=22) | 0.55 (n=22) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 28 | 0 | 20.917 (n=28) | 0.64 (n=28) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 27 | 0 | 21.658 (n=27) | 0.63 (n=27) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 26 | 0 | 22.243 (n=26) | 0.62 (n=26) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 25 | 0 | 21.711 (n=25) | 0.60 (n=25) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 24 | 0 | 21.447 (n=24) | 0.62 (n=24) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 23 | 0 | 20.686 (n=23) | 0.65 (n=23) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 22 | 0 | 16.878 (n=22) | 0.64 (n=22) | - (n=0) |
| electricity_peak_mw | model | 1 | 26 | 0 | 2338.882 (n=26) | 0.85 (n=26) | 0.17 (n=26) |
| electricity_peak_mw | model | 2 | 25 | 0 | 2104.519 (n=25) | 0.80 (n=25) | 0.32 (n=25) |
| electricity_peak_mw | model | 3 | 24 | 0 | 2587.899 (n=24) | 0.88 (n=24) | 0.23 (n=24) |
| electricity_peak_mw | model | 4 | 23 | 0 | 2174.532 (n=23) | 0.91 (n=23) | 0.36 (n=23) |
| electricity_peak_mw | model | 5 | 23 | 0 | 2367.624 (n=23) | 0.87 (n=23) | 0.30 (n=23) |
| electricity_peak_mw | model | 6 | 22 | 0 | 2860.283 (n=22) | 0.91 (n=22) | 0.21 (n=22) |
| electricity_peak_mw | model | 7 | 21 | 0 | 3461.280 (n=21) | 0.81 (n=21) | 0.07 (n=21) |
| electricity_peak_mw | persistence | 1 | 26 | 0 | 2807.500 (n=26) | 0.77 (n=26) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 25 | 0 | 3097.560 (n=25) | 0.88 (n=25) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 24 | 0 | 3360.542 (n=24) | 0.79 (n=24) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 23 | 0 | 3629.826 (n=23) | 0.78 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 23 | 0 | 3365.565 (n=23) | 0.87 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 22 | 0 | 3600.591 (n=22) | 0.95 (n=22) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 21 | 0 | 3715.476 (n=21) | 0.95 (n=21) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 26 | 0 | 3442.538 (n=26) | 0.96 (n=26) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 25 | 0 | 3645.800 (n=25) | 0.96 (n=25) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 24 | 0 | 3630.292 (n=24) | 0.96 (n=24) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 23 | 0 | 3415.652 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 23 | 0 | 3618.957 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 22 | 0 | 3600.591 (n=22) | 0.95 (n=22) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 21 | 0 | 4791.286 (n=21) | 0.95 (n=21) | - (n=0) |
| river_discharge_cfs | model | 1 | 25 | 0 | 168.031 (n=25) | 0.84 (n=25) | -0.23 (n=25) |
| river_discharge_cfs | model | 2 | 24 | 0 | 209.380 (n=24) | 0.71 (n=24) | -0.25 (n=24) |
| river_discharge_cfs | model | 3 | 23 | 0 | 240.646 (n=23) | 0.83 (n=23) | -0.42 (n=23) |
| river_discharge_cfs | model | 4 | 22 | 0 | 245.993 (n=22) | 0.82 (n=22) | -0.35 (n=22) |
| river_discharge_cfs | model | 5 | 21 | 0 | 258.204 (n=21) | 0.90 (n=21) | -0.34 (n=21) |
| river_discharge_cfs | model | 6 | 21 | 0 | 265.021 (n=21) | 0.90 (n=21) | -0.44 (n=21) |
| river_discharge_cfs | model | 7 | 20 | 0 | 285.502 (n=20) | 0.90 (n=20) | -0.41 (n=20) |
| river_discharge_cfs | persistence | 1 | 25 | 0 | 137.142 (n=25) | 0.84 (n=25) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 24 | 0 | 167.545 (n=24) | 0.83 (n=24) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 23 | 0 | 168.906 (n=23) | 0.87 (n=23) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 22 | 0 | 182.056 (n=22) | 0.86 (n=22) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 21 | 0 | 193.358 (n=21) | 0.86 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 21 | 0 | 184.451 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 20 | 0 | 201.979 (n=20) | 0.90 (n=20) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 25 | 0 | 180.470 (n=25) | 0.84 (n=25) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 24 | 0 | 205.535 (n=24) | 0.75 (n=24) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 23 | 0 | 210.576 (n=23) | 0.74 (n=23) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 22 | 0 | 198.668 (n=22) | 0.77 (n=22) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 21 | 0 | 196.724 (n=21) | 0.76 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 21 | 0 | 184.451 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 20 | 0 | 218.404 (n=20) | 1.00 (n=20) | - (n=0) |
<!-- results:end -->
