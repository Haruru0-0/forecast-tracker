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
| weather_tmax | model | 1 | 34 | 0 | 3.699 (n=34) | 0.53 (n=34) | 0.18 (n=34) |
| weather_tmax | model | 2 | 34 | 0 | 4.331 (n=34) | 0.50 (n=34) | 0.08 (n=34) |
| weather_tmax | model | 3 | 33 | 0 | 4.292 (n=33) | 0.42 (n=33) | 0.16 (n=33) |
| weather_tmax | model | 4 | 32 | 0 | 4.475 (n=32) | 0.50 (n=32) | 0.17 (n=32) |
| weather_tmax | model | 5 | 31 | 0 | 4.162 (n=31) | 0.45 (n=31) | 0.23 (n=31) |
| weather_tmax | model | 6 | 30 | 0 | 4.398 (n=30) | 0.37 (n=30) | 0.13 (n=30) |
| weather_tmax | model | 7 | 29 | 0 | 4.029 (n=29) | 0.55 (n=29) | 0.13 (n=29) |
| weather_tmax | persistence | 1 | 34 | 0 | 4.515 (n=34) | 0.35 (n=34) | - (n=0) |
| weather_tmax | persistence | 2 | 34 | 0 | 5.379 (n=34) | 0.32 (n=34) | - (n=0) |
| weather_tmax | persistence | 3 | 33 | 0 | 6.100 (n=33) | 0.36 (n=33) | - (n=0) |
| weather_tmax | persistence | 4 | 32 | 0 | 6.122 (n=32) | 0.34 (n=32) | - (n=0) |
| weather_tmax | persistence | 5 | 31 | 0 | 5.552 (n=31) | 0.45 (n=31) | - (n=0) |
| weather_tmax | persistence | 6 | 30 | 0 | 5.060 (n=30) | 0.57 (n=30) | - (n=0) |
| weather_tmax | persistence | 7 | 29 | 0 | 4.993 (n=29) | 0.59 (n=29) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 34 | 0 | 4.656 (n=34) | 0.68 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 34 | 0 | 4.700 (n=34) | 0.65 (n=34) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 33 | 0 | 5.100 (n=33) | 0.58 (n=33) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 32 | 0 | 5.369 (n=32) | 0.53 (n=32) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 31 | 0 | 5.406 (n=31) | 0.55 (n=31) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 30 | 0 | 5.060 (n=30) | 0.57 (n=30) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 29 | 0 | 4.617 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | model | 1 | 36 | 0 | 13.971 (n=36) | 0.69 (n=36) | 0.23 (n=36) |
| air_quality_aqi | model | 2 | 36 | 0 | 14.522 (n=36) | 0.64 (n=36) | 0.26 (n=36) |
| air_quality_aqi | model | 3 | 35 | 0 | 15.048 (n=35) | 0.69 (n=35) | 0.24 (n=35) |
| air_quality_aqi | model | 4 | 34 | 0 | 14.250 (n=34) | 0.62 (n=34) | 0.25 (n=34) |
| air_quality_aqi | model | 5 | 33 | 0 | 12.830 (n=33) | 0.70 (n=33) | 0.33 (n=33) |
| air_quality_aqi | model | 6 | 32 | 0 | 11.852 (n=32) | 0.75 (n=32) | 0.36 (n=32) |
| air_quality_aqi | model | 7 | 31 | 0 | 13.755 (n=31) | 0.68 (n=31) | 0.27 (n=31) |
| air_quality_aqi | persistence | 1 | 36 | 0 | 18.098 (n=36) | 0.61 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 2 | 36 | 0 | 19.599 (n=36) | 0.64 (n=36) | - (n=0) |
| air_quality_aqi | persistence | 3 | 35 | 0 | 19.677 (n=35) | 0.63 (n=35) | - (n=0) |
| air_quality_aqi | persistence | 4 | 34 | 0 | 19.138 (n=34) | 0.68 (n=34) | - (n=0) |
| air_quality_aqi | persistence | 5 | 33 | 0 | 20.165 (n=33) | 0.61 (n=33) | - (n=0) |
| air_quality_aqi | persistence | 6 | 32 | 0 | 18.514 (n=32) | 0.69 (n=32) | - (n=0) |
| air_quality_aqi | persistence | 7 | 31 | 0 | 19.178 (n=31) | 0.61 (n=31) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 36 | 0 | 18.585 (n=36) | 0.69 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 36 | 0 | 19.532 (n=36) | 0.67 (n=36) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 35 | 0 | 19.724 (n=35) | 0.66 (n=35) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 34 | 0 | 18.916 (n=34) | 0.65 (n=34) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 33 | 0 | 19.172 (n=33) | 0.67 (n=33) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 32 | 0 | 18.514 (n=32) | 0.69 (n=32) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 31 | 0 | 18.841 (n=31) | 0.58 (n=31) | - (n=0) |
| electricity_peak_mw | model | 1 | 33 | 0 | 2313.755 (n=33) | 0.85 (n=33) | 0.14 (n=33) |
| electricity_peak_mw | model | 2 | 33 | 0 | 2193.906 (n=33) | 0.85 (n=33) | 0.22 (n=33) |
| electricity_peak_mw | model | 3 | 32 | 0 | 2585.301 (n=32) | 0.88 (n=32) | 0.16 (n=32) |
| electricity_peak_mw | model | 4 | 31 | 0 | 1954.570 (n=31) | 0.94 (n=31) | 0.35 (n=31) |
| electricity_peak_mw | model | 5 | 30 | 0 | 2150.370 (n=30) | 0.87 (n=30) | 0.32 (n=30) |
| electricity_peak_mw | model | 6 | 29 | 0 | 2499.864 (n=29) | 0.93 (n=29) | 0.23 (n=29) |
| electricity_peak_mw | model | 7 | 28 | 0 | 3056.066 (n=28) | 0.86 (n=28) | 0.07 (n=28) |
| electricity_peak_mw | persistence | 1 | 33 | 0 | 2687.515 (n=33) | 0.79 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 33 | 0 | 2819.606 (n=33) | 0.91 (n=33) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 32 | 0 | 3087.000 (n=32) | 0.84 (n=32) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 31 | 0 | 3311.129 (n=31) | 0.81 (n=31) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 30 | 0 | 3165.367 (n=30) | 0.87 (n=30) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 29 | 0 | 3258.586 (n=29) | 0.93 (n=29) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 28 | 0 | 3271.107 (n=28) | 0.96 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 33 | 0 | 3269.455 (n=33) | 0.94 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 33 | 0 | 3289.394 (n=33) | 0.97 (n=33) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 32 | 0 | 3479.750 (n=32) | 0.94 (n=32) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 31 | 0 | 2996.742 (n=31) | 0.97 (n=31) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 30 | 0 | 3451.300 (n=30) | 0.93 (n=30) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 29 | 0 | 3258.586 (n=29) | 0.93 (n=29) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 28 | 0 | 4223.143 (n=28) | 0.93 (n=28) | - (n=0) |
| river_discharge_cfs | model | 1 | 31 | 0 | 178.828 (n=31) | 0.81 (n=31) | -0.35 (n=31) |
| river_discharge_cfs | model | 2 | 31 | 0 | 236.653 (n=31) | 0.65 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 3 | 30 | 0 | 259.008 (n=30) | 0.70 (n=30) | -0.44 (n=30) |
| river_discharge_cfs | model | 4 | 29 | 0 | 264.449 (n=29) | 0.72 (n=29) | -0.34 (n=29) |
| river_discharge_cfs | model | 5 | 28 | 0 | 273.010 (n=28) | 0.75 (n=28) | -0.34 (n=28) |
| river_discharge_cfs | model | 6 | 27 | 0 | 286.027 (n=27) | 0.74 (n=27) | -0.35 (n=27) |
| river_discharge_cfs | model | 7 | 26 | 0 | 269.029 (n=26) | 0.77 (n=26) | -0.22 (n=26) |
| river_discharge_cfs | persistence | 1 | 31 | 0 | 132.294 (n=31) | 0.81 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 31 | 0 | 160.356 (n=31) | 0.81 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 30 | 0 | 179.698 (n=30) | 0.73 (n=30) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 29 | 0 | 199.621 (n=29) | 0.72 (n=29) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 28 | 0 | 212.400 (n=28) | 0.71 (n=28) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 27 | 0 | 211.397 (n=27) | 0.78 (n=27) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 26 | 0 | 219.918 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 31 | 0 | 177.142 (n=31) | 0.87 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 31 | 0 | 191.506 (n=31) | 0.77 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 30 | 0 | 197.000 (n=30) | 0.77 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 29 | 0 | 197.410 (n=29) | 0.76 (n=29) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 28 | 0 | 203.736 (n=28) | 0.75 (n=28) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 27 | 0 | 211.397 (n=27) | 0.78 (n=27) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 26 | 0 | 233.874 (n=26) | 1.00 (n=26) | - (n=0) |
<!-- results:end -->
