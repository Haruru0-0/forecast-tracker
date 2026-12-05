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
| weather_tmax | model | 1 | 28 | 0 | 3.596 (n=28) | 0.57 (n=28) | 0.18 (n=28) |
| weather_tmax | model | 2 | 27 | 0 | 4.373 (n=27) | 0.52 (n=27) | -0.02 (n=27) |
| weather_tmax | model | 3 | 27 | 0 | 4.487 (n=27) | 0.37 (n=27) | 0.10 (n=27) |
| weather_tmax | model | 4 | 26 | 0 | 4.436 (n=26) | 0.46 (n=26) | 0.11 (n=26) |
| weather_tmax | model | 5 | 25 | 0 | 4.084 (n=25) | 0.44 (n=25) | 0.18 (n=25) |
| weather_tmax | model | 6 | 24 | 0 | 4.398 (n=24) | 0.33 (n=24) | 0.03 (n=24) |
| weather_tmax | model | 7 | 23 | 0 | 4.206 (n=23) | 0.52 (n=23) | 0.03 (n=23) |
| weather_tmax | persistence | 1 | 28 | 0 | 4.382 (n=28) | 0.32 (n=28) | - (n=0) |
| weather_tmax | persistence | 2 | 27 | 0 | 4.926 (n=27) | 0.30 (n=27) | - (n=0) |
| weather_tmax | persistence | 3 | 27 | 0 | 5.626 (n=27) | 0.37 (n=27) | - (n=0) |
| weather_tmax | persistence | 4 | 26 | 0 | 5.585 (n=26) | 0.38 (n=26) | - (n=0) |
| weather_tmax | persistence | 5 | 25 | 0 | 4.968 (n=25) | 0.56 (n=25) | - (n=0) |
| weather_tmax | persistence | 6 | 24 | 0 | 4.529 (n=24) | 0.67 (n=24) | - (n=0) |
| weather_tmax | persistence | 7 | 23 | 0 | 4.326 (n=23) | 0.65 (n=23) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 28 | 0 | 4.364 (n=28) | 0.71 (n=28) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 27 | 0 | 4.300 (n=27) | 0.70 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 27 | 0 | 4.978 (n=27) | 0.59 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 26 | 0 | 4.992 (n=26) | 0.58 (n=26) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 25 | 0 | 5.056 (n=25) | 0.60 (n=25) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 24 | 0 | 4.529 (n=24) | 0.67 (n=24) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 23 | 0 | 5.252 (n=23) | 0.57 (n=23) | - (n=0) |
| air_quality_aqi | model | 1 | 30 | 0 | 13.550 (n=30) | 0.73 (n=30) | 0.26 (n=30) |
| air_quality_aqi | model | 2 | 29 | 0 | 13.466 (n=29) | 0.62 (n=29) | 0.32 (n=29) |
| air_quality_aqi | model | 3 | 29 | 0 | 13.917 (n=29) | 0.69 (n=29) | 0.29 (n=29) |
| air_quality_aqi | model | 4 | 28 | 0 | 12.809 (n=28) | 0.64 (n=28) | 0.32 (n=28) |
| air_quality_aqi | model | 5 | 27 | 0 | 11.272 (n=27) | 0.74 (n=27) | 0.42 (n=27) |
| air_quality_aqi | model | 6 | 26 | 0 | 9.954 (n=26) | 0.77 (n=26) | 0.47 (n=26) |
| air_quality_aqi | model | 7 | 25 | 0 | 12.517 (n=25) | 0.72 (n=25) | 0.25 (n=25) |
| air_quality_aqi | persistence | 1 | 30 | 0 | 18.302 (n=30) | 0.57 (n=30) | - (n=0) |
| air_quality_aqi | persistence | 2 | 29 | 0 | 19.933 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 3 | 29 | 0 | 19.518 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 4 | 28 | 0 | 18.740 (n=28) | 0.68 (n=28) | - (n=0) |
| air_quality_aqi | persistence | 5 | 27 | 0 | 19.402 (n=27) | 0.63 (n=27) | - (n=0) |
| air_quality_aqi | persistence | 6 | 26 | 0 | 18.876 (n=26) | 0.69 (n=26) | - (n=0) |
| air_quality_aqi | persistence | 7 | 25 | 0 | 20.097 (n=25) | 0.60 (n=25) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 30 | 0 | 19.890 (n=30) | 0.67 (n=30) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 29 | 0 | 20.573 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 29 | 0 | 20.459 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 28 | 0 | 19.920 (n=28) | 0.64 (n=28) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 27 | 0 | 19.620 (n=27) | 0.67 (n=27) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 26 | 0 | 18.876 (n=26) | 0.69 (n=26) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 25 | 0 | 16.677 (n=25) | 0.64 (n=25) | - (n=0) |
| electricity_peak_mw | model | 1 | 28 | 0 | 2298.992 (n=28) | 0.86 (n=28) | 0.15 (n=28) |
| electricity_peak_mw | model | 2 | 27 | 0 | 2176.404 (n=27) | 0.81 (n=27) | 0.29 (n=27) |
| electricity_peak_mw | model | 3 | 27 | 0 | 2550.546 (n=27) | 0.89 (n=27) | 0.21 (n=27) |
| electricity_peak_mw | model | 4 | 26 | 0 | 2208.093 (n=26) | 0.92 (n=26) | 0.35 (n=26) |
| electricity_peak_mw | model | 5 | 25 | 0 | 2262.428 (n=25) | 0.88 (n=25) | 0.31 (n=25) |
| electricity_peak_mw | model | 6 | 24 | 0 | 2778.819 (n=24) | 0.92 (n=24) | 0.20 (n=24) |
| electricity_peak_mw | model | 7 | 23 | 0 | 3300.996 (n=23) | 0.83 (n=23) | 0.09 (n=23) |
| electricity_peak_mw | persistence | 1 | 28 | 0 | 2718.036 (n=28) | 0.79 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 27 | 0 | 3070.444 (n=27) | 0.89 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 27 | 0 | 3221.222 (n=27) | 0.81 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 26 | 0 | 3545.731 (n=26) | 0.77 (n=26) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 25 | 0 | 3284.120 (n=25) | 0.88 (n=25) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 24 | 0 | 3492.708 (n=24) | 0.96 (n=24) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 23 | 0 | 3625.000 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 28 | 0 | 3361.357 (n=28) | 0.96 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 27 | 0 | 3671.296 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 27 | 0 | 3593.259 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 26 | 0 | 3401.962 (n=26) | 0.96 (n=26) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 25 | 0 | 3617.040 (n=25) | 0.96 (n=25) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 24 | 0 | 3492.708 (n=24) | 0.96 (n=24) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 23 | 0 | 4548.739 (n=23) | 0.96 (n=23) | - (n=0) |
| river_discharge_cfs | model | 1 | 26 | 0 | 165.643 (n=26) | 0.85 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 2 | 26 | 0 | 196.450 (n=26) | 0.73 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 3 | 26 | 0 | 229.151 (n=26) | 0.81 (n=26) | -0.39 (n=26) |
| river_discharge_cfs | model | 4 | 25 | 0 | 233.404 (n=25) | 0.80 (n=25) | -0.32 (n=25) |
| river_discharge_cfs | model | 5 | 24 | 0 | 246.843 (n=24) | 0.88 (n=24) | -0.33 (n=24) |
| river_discharge_cfs | model | 6 | 23 | 0 | 257.670 (n=23) | 0.87 (n=23) | -0.39 (n=23) |
| river_discharge_cfs | model | 7 | 22 | 0 | 277.589 (n=22) | 0.86 (n=22) | -0.37 (n=22) |
| river_discharge_cfs | persistence | 1 | 26 | 0 | 131.937 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 26 | 0 | 155.538 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 26 | 0 | 164.938 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 25 | 0 | 176.911 (n=25) | 0.84 (n=25) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 24 | 0 | 186.213 (n=24) | 0.83 (n=24) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 23 | 0 | 185.593 (n=23) | 0.83 (n=23) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 22 | 0 | 202.163 (n=22) | 0.86 (n=22) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 26 | 0 | 173.872 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 26 | 0 | 190.118 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 26 | 0 | 201.822 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 25 | 0 | 190.992 (n=25) | 0.80 (n=25) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 24 | 0 | 188.972 (n=24) | 0.79 (n=24) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 23 | 0 | 185.593 (n=23) | 0.83 (n=23) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 22 | 0 | 232.639 (n=22) | 1.00 (n=22) | - (n=0) |
<!-- results:end -->
