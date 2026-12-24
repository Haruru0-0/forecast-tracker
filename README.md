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
| weather_tmax | model | 1 | 46 | 0 | 3.653 (n=46) | 0.59 (n=46) | 0.21 (n=46) |
| weather_tmax | model | 2 | 45 | 0 | 4.258 (n=45) | 0.53 (n=45) | 0.10 (n=45) |
| weather_tmax | model | 3 | 44 | 0 | 4.441 (n=44) | 0.43 (n=44) | 0.14 (n=44) |
| weather_tmax | model | 4 | 43 | 0 | 4.489 (n=43) | 0.51 (n=43) | 0.16 (n=43) |
| weather_tmax | model | 5 | 42 | 0 | 4.368 (n=42) | 0.48 (n=42) | 0.18 (n=42) |
| weather_tmax | model | 6 | 41 | 0 | 4.926 (n=41) | 0.37 (n=41) | 0.03 (n=41) |
| weather_tmax | model | 7 | 40 | 0 | 4.624 (n=40) | 0.50 (n=40) | 0.07 (n=40) |
| weather_tmax | persistence | 1 | 46 | 0 | 4.607 (n=46) | 0.33 (n=46) | - (n=0) |
| weather_tmax | persistence | 2 | 45 | 0 | 5.247 (n=45) | 0.36 (n=45) | - (n=0) |
| weather_tmax | persistence | 3 | 44 | 0 | 5.693 (n=44) | 0.43 (n=44) | - (n=0) |
| weather_tmax | persistence | 4 | 43 | 0 | 5.695 (n=43) | 0.44 (n=43) | - (n=0) |
| weather_tmax | persistence | 5 | 42 | 0 | 5.345 (n=42) | 0.48 (n=42) | - (n=0) |
| weather_tmax | persistence | 6 | 41 | 0 | 5.068 (n=41) | 0.59 (n=41) | - (n=0) |
| weather_tmax | persistence | 7 | 40 | 0 | 4.965 (n=40) | 0.62 (n=40) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 46 | 0 | 4.785 (n=46) | 0.70 (n=46) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 45 | 0 | 4.713 (n=45) | 0.69 (n=45) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 44 | 0 | 5.150 (n=44) | 0.61 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 43 | 0 | 5.372 (n=43) | 0.58 (n=43) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 42 | 0 | 5.310 (n=42) | 0.57 (n=42) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 41 | 0 | 5.685 (n=41) | 0.51 (n=41) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 40 | 0 | 5.097 (n=40) | 0.55 (n=40) | - (n=0) |
| air_quality_aqi | model | 1 | 48 | 0 | 14.805 (n=48) | 0.71 (n=48) | 0.21 (n=48) |
| air_quality_aqi | model | 2 | 47 | 0 | 15.404 (n=47) | 0.66 (n=47) | 0.21 (n=47) |
| air_quality_aqi | model | 3 | 46 | 0 | 15.280 (n=46) | 0.72 (n=46) | 0.23 (n=46) |
| air_quality_aqi | model | 4 | 45 | 0 | 14.511 (n=45) | 0.69 (n=45) | 0.24 (n=45) |
| air_quality_aqi | model | 5 | 44 | 0 | 13.097 (n=44) | 0.73 (n=44) | 0.33 (n=44) |
| air_quality_aqi | model | 6 | 43 | 0 | 12.669 (n=43) | 0.79 (n=43) | 0.30 (n=43) |
| air_quality_aqi | model | 7 | 42 | 0 | 14.260 (n=42) | 0.71 (n=42) | 0.18 (n=42) |
| air_quality_aqi | persistence | 1 | 48 | 0 | 19.966 (n=48) | 0.58 (n=48) | - (n=0) |
| air_quality_aqi | persistence | 2 | 47 | 0 | 21.836 (n=47) | 0.62 (n=47) | - (n=0) |
| air_quality_aqi | persistence | 3 | 46 | 0 | 20.809 (n=46) | 0.63 (n=46) | - (n=0) |
| air_quality_aqi | persistence | 4 | 45 | 0 | 20.294 (n=45) | 0.69 (n=45) | - (n=0) |
| air_quality_aqi | persistence | 5 | 44 | 0 | 20.728 (n=44) | 0.64 (n=44) | - (n=0) |
| air_quality_aqi | persistence | 6 | 43 | 0 | 18.353 (n=43) | 0.72 (n=43) | - (n=0) |
| air_quality_aqi | persistence | 7 | 42 | 0 | 17.430 (n=42) | 0.69 (n=42) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 48 | 0 | 18.627 (n=48) | 0.73 (n=48) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 47 | 0 | 19.446 (n=47) | 0.70 (n=47) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 46 | 0 | 19.873 (n=46) | 0.70 (n=46) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 45 | 0 | 19.111 (n=45) | 0.69 (n=45) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 44 | 0 | 19.470 (n=44) | 0.70 (n=44) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 43 | 0 | 18.202 (n=43) | 0.70 (n=43) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 42 | 0 | 18.885 (n=42) | 0.57 (n=42) | - (n=0) |
| electricity_peak_mw | model | 1 | 45 | 0 | 2520.876 (n=45) | 0.84 (n=45) | 0.12 (n=45) |
| electricity_peak_mw | model | 2 | 44 | 0 | 2429.768 (n=44) | 0.86 (n=44) | 0.27 (n=44) |
| electricity_peak_mw | model | 3 | 43 | 0 | 2926.949 (n=43) | 0.86 (n=43) | 0.19 (n=43) |
| electricity_peak_mw | model | 4 | 42 | 0 | 2489.517 (n=42) | 0.88 (n=42) | 0.31 (n=42) |
| electricity_peak_mw | model | 5 | 41 | 0 | 2643.450 (n=41) | 0.85 (n=41) | 0.27 (n=41) |
| electricity_peak_mw | model | 6 | 40 | 0 | 2825.481 (n=40) | 0.93 (n=40) | 0.19 (n=40) |
| electricity_peak_mw | model | 7 | 39 | 0 | 3158.812 (n=39) | 0.85 (n=39) | 0.12 (n=39) |
| electricity_peak_mw | persistence | 1 | 45 | 0 | 2877.978 (n=45) | 0.80 (n=45) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 44 | 0 | 3340.477 (n=44) | 0.82 (n=44) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 43 | 0 | 3617.465 (n=43) | 0.77 (n=43) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 42 | 0 | 3911.310 (n=42) | 0.74 (n=42) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 41 | 0 | 3623.756 (n=41) | 0.83 (n=41) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 40 | 0 | 3473.550 (n=40) | 0.93 (n=40) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 39 | 0 | 3595.128 (n=39) | 0.90 (n=39) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 45 | 0 | 3785.911 (n=45) | 0.91 (n=45) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 44 | 0 | 3835.955 (n=44) | 0.93 (n=44) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 43 | 0 | 3911.395 (n=43) | 0.88 (n=43) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 42 | 0 | 3626.500 (n=42) | 0.90 (n=42) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 41 | 0 | 3907.902 (n=41) | 0.88 (n=41) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 40 | 0 | 3476.525 (n=40) | 0.90 (n=40) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 39 | 0 | 3790.282 (n=39) | 0.90 (n=39) | - (n=0) |
| river_discharge_cfs | model | 1 | 37 | 1 | 213.045 (n=37) | 0.76 (n=37) | -0.45 (n=37) |
| river_discharge_cfs | model | 2 | 37 | 0 | 262.649 (n=37) | 0.65 (n=37) | -0.40 (n=37) |
| river_discharge_cfs | model | 3 | 35 | 1 | 284.170 (n=35) | 0.69 (n=35) | -0.40 (n=35) |
| river_discharge_cfs | model | 4 | 33 | 2 | 291.966 (n=33) | 0.70 (n=33) | -0.49 (n=33) |
| river_discharge_cfs | model | 5 | 33 | 2 | 319.535 (n=33) | 0.67 (n=33) | -0.49 (n=33) |
| river_discharge_cfs | model | 6 | 33 | 1 | 343.733 (n=33) | 0.64 (n=33) | -0.55 (n=33) |
| river_discharge_cfs | model | 7 | 32 | 1 | 317.442 (n=32) | 0.69 (n=32) | -0.50 (n=32) |
| river_discharge_cfs | persistence | 1 | 37 | 1 | 146.850 (n=37) | 0.76 (n=37) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 37 | 0 | 187.378 (n=37) | 0.73 (n=37) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 35 | 1 | 203.231 (n=35) | 0.71 (n=35) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 33 | 2 | 196.569 (n=33) | 0.73 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 33 | 2 | 214.498 (n=33) | 0.67 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 33 | 1 | 221.056 (n=33) | 0.76 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 32 | 1 | 211.539 (n=32) | 0.81 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 37 | 1 | 185.383 (n=37) | 0.86 (n=37) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 37 | 0 | 194.167 (n=37) | 0.78 (n=37) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 35 | 1 | 208.719 (n=35) | 0.74 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 33 | 2 | 197.645 (n=33) | 0.76 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 33 | 2 | 223.714 (n=33) | 0.73 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 33 | 1 | 240.576 (n=33) | 0.76 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 32 | 1 | 226.302 (n=32) | 1.00 (n=32) | - (n=0) |
<!-- results:end -->
