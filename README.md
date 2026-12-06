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
| weather_tmax | model | 1 | 29 | 0 | 3.637 (n=29) | 0.55 (n=29) | 0.17 (n=29) |
| weather_tmax | model | 2 | 28 | 0 | 4.361 (n=28) | 0.50 (n=28) | 0.03 (n=28) |
| weather_tmax | model | 3 | 27 | 0 | 4.487 (n=27) | 0.37 (n=27) | 0.10 (n=27) |
| weather_tmax | model | 4 | 27 | 0 | 4.553 (n=27) | 0.44 (n=27) | 0.12 (n=27) |
| weather_tmax | model | 5 | 26 | 0 | 4.126 (n=26) | 0.42 (n=26) | 0.17 (n=26) |
| weather_tmax | model | 6 | 25 | 0 | 4.468 (n=25) | 0.32 (n=25) | 0.07 (n=25) |
| weather_tmax | model | 7 | 24 | 0 | 4.225 (n=24) | 0.50 (n=24) | 0.11 (n=24) |
| weather_tmax | persistence | 1 | 29 | 0 | 4.393 (n=29) | 0.31 (n=29) | - (n=0) |
| weather_tmax | persistence | 2 | 28 | 0 | 4.954 (n=28) | 0.29 (n=28) | - (n=0) |
| weather_tmax | persistence | 3 | 27 | 0 | 5.626 (n=27) | 0.37 (n=27) | - (n=0) |
| weather_tmax | persistence | 4 | 27 | 0 | 5.615 (n=27) | 0.37 (n=27) | - (n=0) |
| weather_tmax | persistence | 5 | 26 | 0 | 4.977 (n=26) | 0.54 (n=26) | - (n=0) |
| weather_tmax | persistence | 6 | 25 | 0 | 4.800 (n=25) | 0.64 (n=25) | - (n=0) |
| weather_tmax | persistence | 7 | 24 | 0 | 4.746 (n=24) | 0.62 (n=24) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 29 | 0 | 4.552 (n=29) | 0.69 (n=29) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 28 | 0 | 4.496 (n=28) | 0.68 (n=28) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 27 | 0 | 4.978 (n=27) | 0.59 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 27 | 0 | 5.170 (n=27) | 0.56 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 26 | 0 | 5.238 (n=26) | 0.58 (n=26) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 25 | 0 | 4.800 (n=25) | 0.64 (n=25) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 24 | 0 | 5.213 (n=24) | 0.54 (n=24) | - (n=0) |
| air_quality_aqi | model | 1 | 31 | 0 | 13.650 (n=31) | 0.71 (n=31) | 0.25 (n=31) |
| air_quality_aqi | model | 2 | 30 | 0 | 13.428 (n=30) | 0.63 (n=30) | 0.32 (n=30) |
| air_quality_aqi | model | 3 | 29 | 0 | 13.917 (n=29) | 0.69 (n=29) | 0.29 (n=29) |
| air_quality_aqi | model | 4 | 29 | 0 | 12.707 (n=29) | 0.66 (n=29) | 0.30 (n=29) |
| air_quality_aqi | model | 5 | 28 | 0 | 11.325 (n=28) | 0.75 (n=28) | 0.41 (n=28) |
| air_quality_aqi | model | 6 | 27 | 0 | 9.901 (n=27) | 0.78 (n=27) | 0.47 (n=27) |
| air_quality_aqi | model | 7 | 26 | 0 | 12.514 (n=26) | 0.73 (n=26) | 0.25 (n=26) |
| air_quality_aqi | persistence | 1 | 31 | 0 | 18.143 (n=31) | 0.58 (n=31) | - (n=0) |
| air_quality_aqi | persistence | 2 | 30 | 0 | 19.810 (n=30) | 0.63 (n=30) | - (n=0) |
| air_quality_aqi | persistence | 3 | 29 | 0 | 19.518 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 4 | 29 | 0 | 18.183 (n=29) | 0.69 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 5 | 28 | 0 | 19.791 (n=28) | 0.61 (n=28) | - (n=0) |
| air_quality_aqi | persistence | 6 | 27 | 0 | 18.529 (n=27) | 0.70 (n=27) | - (n=0) |
| air_quality_aqi | persistence | 7 | 26 | 0 | 19.345 (n=26) | 0.62 (n=26) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 31 | 0 | 19.554 (n=31) | 0.68 (n=31) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 30 | 0 | 20.203 (n=30) | 0.67 (n=30) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 29 | 0 | 20.459 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 29 | 0 | 19.561 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 28 | 0 | 19.258 (n=28) | 0.68 (n=28) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 27 | 0 | 18.529 (n=27) | 0.70 (n=27) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 26 | 0 | 16.691 (n=26) | 0.65 (n=26) | - (n=0) |
| electricity_peak_mw | model | 1 | 28 | 0 | 2298.992 (n=28) | 0.86 (n=28) | 0.15 (n=28) |
| electricity_peak_mw | model | 2 | 28 | 0 | 2242.478 (n=28) | 0.82 (n=28) | 0.25 (n=28) |
| electricity_peak_mw | model | 3 | 27 | 0 | 2550.546 (n=27) | 0.89 (n=27) | 0.21 (n=27) |
| electricity_peak_mw | model | 4 | 27 | 0 | 2143.878 (n=27) | 0.93 (n=27) | 0.35 (n=27) |
| electricity_peak_mw | model | 5 | 26 | 0 | 2207.470 (n=26) | 0.88 (n=26) | 0.34 (n=26) |
| electricity_peak_mw | model | 6 | 25 | 0 | 2673.076 (n=25) | 0.92 (n=25) | 0.21 (n=25) |
| electricity_peak_mw | model | 7 | 24 | 0 | 3251.283 (n=24) | 0.83 (n=24) | 0.08 (n=24) |
| electricity_peak_mw | persistence | 1 | 28 | 0 | 2718.036 (n=28) | 0.79 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 28 | 0 | 3000.464 (n=28) | 0.89 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 27 | 0 | 3221.222 (n=27) | 0.81 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 27 | 0 | 3544.037 (n=27) | 0.78 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 26 | 0 | 3365.154 (n=26) | 0.85 (n=26) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 25 | 0 | 3402.880 (n=25) | 0.96 (n=25) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 24 | 0 | 3537.333 (n=24) | 0.96 (n=24) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 28 | 0 | 3361.357 (n=28) | 0.96 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 28 | 0 | 3584.714 (n=28) | 0.96 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 27 | 0 | 3593.259 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 27 | 0 | 3322.148 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 26 | 0 | 3525.885 (n=26) | 0.96 (n=26) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 25 | 0 | 3402.880 (n=25) | 0.96 (n=25) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 24 | 0 | 4478.167 (n=24) | 0.96 (n=24) | - (n=0) |
| river_discharge_cfs | model | 1 | 26 | 0 | 165.643 (n=26) | 0.85 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 2 | 26 | 0 | 196.450 (n=26) | 0.73 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 3 | 26 | 0 | 229.151 (n=26) | 0.81 (n=26) | -0.39 (n=26) |
| river_discharge_cfs | model | 4 | 26 | 0 | 241.418 (n=26) | 0.77 (n=26) | -0.29 (n=26) |
| river_discharge_cfs | model | 5 | 25 | 0 | 254.775 (n=25) | 0.84 (n=25) | -0.29 (n=25) |
| river_discharge_cfs | model | 6 | 24 | 0 | 266.609 (n=24) | 0.83 (n=24) | -0.35 (n=24) |
| river_discharge_cfs | model | 7 | 23 | 0 | 284.043 (n=23) | 0.83 (n=23) | -0.33 (n=23) |
| river_discharge_cfs | persistence | 1 | 26 | 0 | 131.937 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 26 | 0 | 155.538 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 26 | 0 | 164.938 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 26 | 0 | 186.998 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 25 | 0 | 197.031 (n=25) | 0.80 (n=25) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 24 | 0 | 196.793 (n=24) | 0.79 (n=24) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 23 | 0 | 213.077 (n=23) | 0.83 (n=23) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 26 | 0 | 173.872 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 26 | 0 | 190.118 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 26 | 0 | 201.822 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 26 | 0 | 201.123 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 25 | 0 | 199.589 (n=25) | 0.76 (n=25) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 24 | 0 | 196.793 (n=24) | 0.79 (n=24) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 23 | 0 | 236.720 (n=23) | 1.00 (n=23) | - (n=0) |
<!-- results:end -->
