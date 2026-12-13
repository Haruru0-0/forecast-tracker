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
| weather_tmax | model | 1 | 35 | 0 | 3.706 (n=35) | 0.54 (n=35) | 0.18 (n=35) |
| weather_tmax | model | 2 | 34 | 0 | 4.331 (n=34) | 0.50 (n=34) | 0.08 (n=34) |
| weather_tmax | model | 3 | 34 | 0 | 4.286 (n=34) | 0.44 (n=34) | 0.18 (n=34) |
| weather_tmax | model | 4 | 33 | 0 | 4.380 (n=33) | 0.52 (n=33) | 0.20 (n=33) |
| weather_tmax | model | 5 | 32 | 0 | 4.101 (n=32) | 0.47 (n=32) | 0.26 (n=32) |
| weather_tmax | model | 6 | 31 | 0 | 4.351 (n=31) | 0.39 (n=31) | 0.16 (n=31) |
| weather_tmax | model | 7 | 30 | 0 | 3.966 (n=30) | 0.57 (n=30) | 0.11 (n=30) |
| weather_tmax | persistence | 1 | 35 | 0 | 4.503 (n=35) | 0.34 (n=35) | - (n=0) |
| weather_tmax | persistence | 2 | 34 | 0 | 5.379 (n=34) | 0.32 (n=34) | - (n=0) |
| weather_tmax | persistence | 3 | 34 | 0 | 6.044 (n=34) | 0.38 (n=34) | - (n=0) |
| weather_tmax | persistence | 4 | 33 | 0 | 6.139 (n=33) | 0.33 (n=33) | - (n=0) |
| weather_tmax | persistence | 5 | 32 | 0 | 5.634 (n=32) | 0.44 (n=32) | - (n=0) |
| weather_tmax | persistence | 6 | 31 | 0 | 5.210 (n=31) | 0.55 (n=31) | - (n=0) |
| weather_tmax | persistence | 7 | 30 | 0 | 5.080 (n=30) | 0.57 (n=30) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 35 | 0 | 4.794 (n=35) | 0.66 (n=35) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 34 | 0 | 4.700 (n=34) | 0.65 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 34 | 0 | 5.229 (n=34) | 0.56 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 33 | 0 | 5.494 (n=33) | 0.52 (n=33) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 32 | 0 | 5.534 (n=32) | 0.53 (n=32) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 31 | 0 | 5.210 (n=31) | 0.55 (n=31) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 30 | 0 | 4.473 (n=30) | 0.63 (n=30) | - (n=0) |
| air_quality_aqi | model | 1 | 37 | 0 | 13.821 (n=37) | 0.70 (n=37) | 0.22 (n=37) |
| air_quality_aqi | model | 2 | 36 | 0 | 14.522 (n=36) | 0.64 (n=36) | 0.26 (n=36) |
| air_quality_aqi | model | 3 | 36 | 0 | 15.002 (n=36) | 0.69 (n=36) | 0.23 (n=36) |
| air_quality_aqi | model | 4 | 35 | 0 | 14.122 (n=35) | 0.63 (n=35) | 0.25 (n=35) |
| air_quality_aqi | model | 5 | 34 | 0 | 12.847 (n=34) | 0.71 (n=34) | 0.32 (n=34) |
| air_quality_aqi | model | 6 | 33 | 0 | 11.885 (n=33) | 0.76 (n=33) | 0.35 (n=33) |
| air_quality_aqi | model | 7 | 32 | 0 | 13.734 (n=32) | 0.69 (n=32) | 0.25 (n=32) |
| air_quality_aqi | persistence | 1 | 37 | 0 | 17.729 (n=37) | 0.62 (n=37) | - (n=0) |
| air_quality_aqi | persistence | 2 | 36 | 0 | 19.599 (n=36) | 0.64 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 3 | 36 | 0 | 19.659 (n=36) | 0.64 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 4 | 35 | 0 | 19.026 (n=35) | 0.69 (n=35) | - (n=0) |
| air_quality_aqi | persistence | 5 | 34 | 0 | 19.721 (n=34) | 0.62 (n=34) | - (n=0) |
| air_quality_aqi | persistence | 6 | 33 | 0 | 18.383 (n=33) | 0.70 (n=33) | - (n=0) |
| air_quality_aqi | persistence | 7 | 32 | 0 | 18.907 (n=32) | 0.62 (n=32) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 37 | 0 | 18.467 (n=37) | 0.70 (n=37) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 36 | 0 | 19.532 (n=36) | 0.67 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 36 | 0 | 19.571 (n=36) | 0.67 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 35 | 0 | 18.782 (n=35) | 0.66 (n=35) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 34 | 0 | 19.026 (n=34) | 0.68 (n=34) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 33 | 0 | 18.383 (n=33) | 0.70 (n=33) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 32 | 0 | 18.399 (n=32) | 0.59 (n=32) | - (n=0) |
| electricity_peak_mw | model | 1 | 34 | 0 | 2359.899 (n=34) | 0.85 (n=34) | 0.10 (n=34) |
| electricity_peak_mw | model | 2 | 33 | 0 | 2193.906 (n=33) | 0.85 (n=33) | 0.22 (n=33) |
| electricity_peak_mw | model | 3 | 33 | 0 | 2620.589 (n=33) | 0.88 (n=33) | 0.16 (n=33) |
| electricity_peak_mw | model | 4 | 32 | 0 | 1984.014 (n=32) | 0.94 (n=32) | 0.33 (n=32) |
| electricity_peak_mw | model | 5 | 31 | 0 | 2151.222 (n=31) | 0.87 (n=31) | 0.31 (n=31) |
| electricity_peak_mw | model | 6 | 30 | 0 | 2525.989 (n=30) | 0.93 (n=30) | 0.22 (n=30) |
| electricity_peak_mw | model | 7 | 29 | 0 | 3015.597 (n=29) | 0.86 (n=29) | 0.07 (n=29) |
| electricity_peak_mw | persistence | 1 | 34 | 0 | 2634.500 (n=34) | 0.79 (n=34) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 33 | 0 | 2819.606 (n=33) | 0.91 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 33 | 0 | 3123.970 (n=33) | 0.85 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 32 | 0 | 3384.562 (n=32) | 0.78 (n=32) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 31 | 0 | 3108.290 (n=31) | 0.87 (n=31) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 30 | 0 | 3224.700 (n=30) | 0.93 (n=30) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 29 | 0 | 3249.069 (n=29) | 0.97 (n=29) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 34 | 0 | 3239.235 (n=34) | 0.94 (n=34) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 33 | 0 | 3289.394 (n=33) | 0.97 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 33 | 0 | 3442.242 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 32 | 0 | 2973.156 (n=32) | 0.97 (n=32) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 31 | 0 | 3412.290 (n=31) | 0.94 (n=31) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 30 | 0 | 3224.700 (n=30) | 0.93 (n=30) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 29 | 0 | 4197.828 (n=29) | 0.93 (n=29) | - (n=0) |
| river_discharge_cfs | model | 1 | 31 | 0 | 178.828 (n=31) | 0.81 (n=31) | -0.35 (n=31) |
| river_discharge_cfs | model | 2 | 31 | 0 | 236.653 (n=31) | 0.65 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 3 | 31 | 0 | 268.190 (n=31) | 0.68 (n=31) | -0.50 (n=31) |
| river_discharge_cfs | model | 4 | 30 | 0 | 283.676 (n=30) | 0.70 (n=30) | -0.39 (n=30) |
| river_discharge_cfs | model | 5 | 29 | 0 | 292.947 (n=29) | 0.72 (n=29) | -0.39 (n=29) |
| river_discharge_cfs | model | 6 | 28 | 0 | 304.544 (n=28) | 0.71 (n=28) | -0.39 (n=28) |
| river_discharge_cfs | model | 7 | 27 | 0 | 279.779 (n=27) | 0.74 (n=27) | -0.24 (n=27) |
| river_discharge_cfs | persistence | 1 | 31 | 0 | 132.294 (n=31) | 0.81 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 31 | 0 | 160.356 (n=31) | 0.81 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 31 | 0 | 178.499 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 30 | 0 | 203.568 (n=30) | 0.70 (n=30) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 29 | 0 | 214.901 (n=29) | 0.69 (n=29) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 28 | 0 | 219.069 (n=28) | 0.75 (n=28) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 27 | 0 | 225.363 (n=27) | 0.81 (n=27) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 31 | 0 | 177.142 (n=31) | 0.87 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 31 | 0 | 191.506 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 31 | 0 | 204.394 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 30 | 0 | 205.036 (n=30) | 0.73 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 29 | 0 | 211.407 (n=29) | 0.72 (n=29) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 28 | 0 | 219.069 (n=28) | 0.75 (n=28) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 27 | 0 | 226.256 (n=27) | 1.00 (n=27) | - (n=0) |
<!-- results:end -->
