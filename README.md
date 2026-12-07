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
| weather_tmax | model | 1 | 30 | 0 | 3.589 (n=30) | 0.57 (n=30) | 0.16 (n=30) |
| weather_tmax | model | 2 | 29 | 0 | 4.317 (n=29) | 0.52 (n=29) | 0.02 (n=29) |
| weather_tmax | model | 3 | 28 | 0 | 4.373 (n=28) | 0.39 (n=28) | 0.10 (n=28) |
| weather_tmax | model | 4 | 27 | 0 | 4.553 (n=27) | 0.44 (n=27) | 0.12 (n=27) |
| weather_tmax | model | 5 | 27 | 0 | 4.155 (n=27) | 0.41 (n=27) | 0.16 (n=27) |
| weather_tmax | model | 6 | 26 | 0 | 4.459 (n=26) | 0.31 (n=26) | 0.06 (n=26) |
| weather_tmax | model | 7 | 25 | 0 | 4.178 (n=25) | 0.52 (n=25) | 0.16 (n=25) |
| weather_tmax | persistence | 1 | 30 | 0 | 4.260 (n=30) | 0.33 (n=30) | - (n=0) |
| weather_tmax | persistence | 2 | 29 | 0 | 4.893 (n=29) | 0.31 (n=29) | - (n=0) |
| weather_tmax | persistence | 3 | 28 | 0 | 5.575 (n=28) | 0.39 (n=28) | - (n=0) |
| weather_tmax | persistence | 4 | 27 | 0 | 5.615 (n=27) | 0.37 (n=27) | - (n=0) |
| weather_tmax | persistence | 5 | 27 | 0 | 4.974 (n=27) | 0.52 (n=27) | - (n=0) |
| weather_tmax | persistence | 6 | 26 | 0 | 4.758 (n=26) | 0.62 (n=26) | - (n=0) |
| weather_tmax | persistence | 7 | 25 | 0 | 4.948 (n=25) | 0.60 (n=25) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 30 | 0 | 4.457 (n=30) | 0.70 (n=30) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 29 | 0 | 4.400 (n=29) | 0.69 (n=29) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 28 | 0 | 4.861 (n=28) | 0.61 (n=28) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 27 | 0 | 5.170 (n=27) | 0.56 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 27 | 0 | 5.107 (n=27) | 0.59 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 26 | 0 | 4.758 (n=26) | 0.62 (n=26) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 25 | 0 | 5.048 (n=25) | 0.56 (n=25) | - (n=0) |
| air_quality_aqi | model | 1 | 32 | 0 | 13.257 (n=32) | 0.72 (n=32) | 0.25 (n=32) |
| air_quality_aqi | model | 2 | 31 | 0 | 13.139 (n=31) | 0.65 (n=31) | 0.32 (n=31) |
| air_quality_aqi | model | 3 | 30 | 0 | 13.608 (n=30) | 0.70 (n=30) | 0.29 (n=30) |
| air_quality_aqi | model | 4 | 29 | 0 | 12.707 (n=29) | 0.66 (n=29) | 0.30 (n=29) |
| air_quality_aqi | model | 5 | 29 | 0 | 10.940 (n=29) | 0.76 (n=29) | 0.43 (n=29) |
| air_quality_aqi | model | 6 | 28 | 0 | 9.803 (n=28) | 0.79 (n=28) | 0.47 (n=28) |
| air_quality_aqi | model | 7 | 27 | 0 | 12.222 (n=27) | 0.74 (n=27) | 0.30 (n=27) |
| air_quality_aqi | persistence | 1 | 32 | 0 | 17.745 (n=32) | 0.59 (n=32) | - (n=0) |
| air_quality_aqi | persistence | 2 | 31 | 0 | 19.308 (n=31) | 0.65 (n=31) | - (n=0) |
| air_quality_aqi | persistence | 3 | 30 | 0 | 19.105 (n=30) | 0.63 (n=30) | - (n=0) |
| air_quality_aqi | persistence | 4 | 29 | 0 | 18.183 (n=29) | 0.69 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 5 | 29 | 0 | 19.334 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 6 | 28 | 0 | 18.623 (n=28) | 0.71 (n=28) | - (n=0) |
| air_quality_aqi | persistence | 7 | 27 | 0 | 18.643 (n=27) | 0.63 (n=27) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 32 | 0 | 19.605 (n=32) | 0.69 (n=32) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 31 | 0 | 20.235 (n=31) | 0.68 (n=31) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 30 | 0 | 20.483 (n=30) | 0.67 (n=30) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 29 | 0 | 19.561 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 29 | 0 | 19.324 (n=29) | 0.69 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 28 | 0 | 18.623 (n=28) | 0.71 (n=28) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 27 | 0 | 17.362 (n=27) | 0.63 (n=27) | - (n=0) |
| electricity_peak_mw | model | 1 | 29 | 0 | 2274.283 (n=29) | 0.86 (n=29) | 0.15 (n=29) |
| electricity_peak_mw | model | 2 | 28 | 0 | 2242.478 (n=28) | 0.82 (n=28) | 0.25 (n=28) |
| electricity_peak_mw | model | 3 | 28 | 0 | 2626.781 (n=28) | 0.89 (n=28) | 0.17 (n=28) |
| electricity_peak_mw | model | 4 | 27 | 0 | 2143.878 (n=27) | 0.93 (n=27) | 0.35 (n=27) |
| electricity_peak_mw | model | 5 | 27 | 0 | 2257.262 (n=27) | 0.85 (n=27) | 0.34 (n=27) |
| electricity_peak_mw | model | 6 | 26 | 0 | 2652.784 (n=26) | 0.92 (n=26) | 0.24 (n=26) |
| electricity_peak_mw | model | 7 | 25 | 0 | 3241.226 (n=25) | 0.84 (n=25) | 0.07 (n=25) |
| electricity_peak_mw | persistence | 1 | 29 | 0 | 2666.931 (n=29) | 0.79 (n=29) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 28 | 0 | 3000.464 (n=28) | 0.89 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 28 | 0 | 3176.071 (n=28) | 0.82 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 27 | 0 | 3544.037 (n=27) | 0.78 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 27 | 0 | 3401.481 (n=27) | 0.85 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 26 | 0 | 3511.885 (n=26) | 0.92 (n=26) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 25 | 0 | 3479.560 (n=25) | 0.96 (n=25) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 29 | 0 | 3460.517 (n=29) | 0.93 (n=29) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 28 | 0 | 3584.714 (n=28) | 0.96 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 28 | 0 | 3687.679 (n=28) | 0.93 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 27 | 0 | 3322.148 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 27 | 0 | 3626.296 (n=27) | 0.93 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 26 | 0 | 3511.885 (n=26) | 0.92 (n=26) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 25 | 0 | 4486.000 (n=25) | 0.92 (n=25) | - (n=0) |
| river_discharge_cfs | model | 1 | 27 | 0 | 161.674 (n=27) | 0.85 (n=27) | -0.24 (n=27) |
| river_discharge_cfs | model | 2 | 26 | 0 | 196.450 (n=26) | 0.73 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 3 | 26 | 0 | 229.151 (n=26) | 0.81 (n=26) | -0.39 (n=26) |
| river_discharge_cfs | model | 4 | 26 | 0 | 241.418 (n=26) | 0.77 (n=26) | -0.29 (n=26) |
| river_discharge_cfs | model | 5 | 26 | 0 | 256.586 (n=26) | 0.81 (n=26) | -0.28 (n=26) |
| river_discharge_cfs | model | 6 | 25 | 0 | 270.123 (n=25) | 0.80 (n=25) | -0.34 (n=25) |
| river_discharge_cfs | model | 7 | 24 | 0 | 279.688 (n=24) | 0.79 (n=24) | -0.29 (n=24) |
| river_discharge_cfs | persistence | 1 | 27 | 0 | 130.088 (n=27) | 0.85 (n=27) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 26 | 0 | 155.538 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 26 | 0 | 164.938 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 26 | 0 | 186.998 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 26 | 0 | 200.911 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 25 | 0 | 201.537 (n=25) | 0.80 (n=25) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 24 | 0 | 217.245 (n=24) | 0.83 (n=24) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 27 | 0 | 179.114 (n=27) | 0.85 (n=27) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 26 | 0 | 190.118 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 26 | 0 | 201.822 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 26 | 0 | 201.123 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 26 | 0 | 204.043 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 25 | 0 | 201.537 (n=25) | 0.80 (n=25) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 24 | 0 | 235.794 (n=24) | 1.00 (n=24) | - (n=0) |
<!-- results:end -->
