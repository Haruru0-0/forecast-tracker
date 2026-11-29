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
| weather_tmax | model | 1 | 23 | 0 | 3.780 (n=23) | 0.57 (n=23) | 0.10 (n=23) |
| weather_tmax | model | 2 | 22 | 0 | 4.704 (n=22) | 0.45 (n=22) | -0.13 (n=22) |
| weather_tmax | model | 3 | 21 | 0 | 5.032 (n=21) | 0.29 (n=21) | -0.07 (n=21) |
| weather_tmax | model | 4 | 20 | 0 | 4.850 (n=20) | 0.45 (n=20) | -0.03 (n=20) |
| weather_tmax | model | 5 | 19 | 0 | 4.312 (n=19) | 0.37 (n=19) | 0.02 (n=19) |
| weather_tmax | model | 6 | 18 | 0 | 4.755 (n=18) | 0.28 (n=18) | -0.24 (n=18) |
| weather_tmax | model | 7 | 17 | 0 | 4.765 (n=17) | 0.41 (n=17) | -0.42 (n=17) |
| weather_tmax | persistence | 1 | 23 | 0 | 4.191 (n=23) | 0.30 (n=23) | - (n=0) |
| weather_tmax | persistence | 2 | 22 | 0 | 4.914 (n=22) | 0.27 (n=22) | - (n=0) |
| weather_tmax | persistence | 3 | 21 | 0 | 5.524 (n=21) | 0.38 (n=21) | - (n=0) |
| weather_tmax | persistence | 4 | 20 | 0 | 5.175 (n=20) | 0.45 (n=20) | - (n=0) |
| weather_tmax | persistence | 5 | 19 | 0 | 4.379 (n=19) | 0.63 (n=19) | - (n=0) |
| weather_tmax | persistence | 6 | 18 | 0 | 3.839 (n=18) | 0.72 (n=18) | - (n=0) |
| weather_tmax | persistence | 7 | 17 | 0 | 3.347 (n=17) | 0.76 (n=17) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 23 | 0 | 4.239 (n=23) | 0.74 (n=23) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 22 | 0 | 4.155 (n=22) | 0.73 (n=22) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 21 | 0 | 4.719 (n=21) | 0.62 (n=21) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 20 | 0 | 4.725 (n=20) | 0.60 (n=20) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 19 | 0 | 4.795 (n=19) | 0.63 (n=19) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 18 | 0 | 3.839 (n=18) | 0.72 (n=18) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 17 | 0 | 5.988 (n=17) | 0.53 (n=17) | - (n=0) |
| air_quality_aqi | model | 1 | 25 | 0 | 13.051 (n=25) | 0.76 (n=25) | 0.27 (n=25) |
| air_quality_aqi | model | 2 | 24 | 0 | 14.108 (n=24) | 0.62 (n=24) | 0.34 (n=24) |
| air_quality_aqi | model | 3 | 23 | 0 | 14.835 (n=23) | 0.65 (n=23) | 0.32 (n=23) |
| air_quality_aqi | model | 4 | 22 | 0 | 13.561 (n=22) | 0.59 (n=22) | 0.32 (n=22) |
| air_quality_aqi | model | 5 | 21 | 0 | 11.028 (n=21) | 0.71 (n=21) | 0.49 (n=21) |
| air_quality_aqi | model | 6 | 20 | 0 | 10.039 (n=20) | 0.75 (n=20) | 0.52 (n=20) |
| air_quality_aqi | model | 7 | 19 | 0 | 12.104 (n=19) | 0.68 (n=19) | 0.31 (n=19) |
| air_quality_aqi | persistence | 1 | 25 | 0 | 17.854 (n=25) | 0.56 (n=25) | - (n=0) |
| air_quality_aqi | persistence | 2 | 24 | 0 | 21.294 (n=24) | 0.54 (n=24) | - (n=0) |
| air_quality_aqi | persistence | 3 | 23 | 0 | 21.843 (n=23) | 0.52 (n=23) | - (n=0) |
| air_quality_aqi | persistence | 4 | 22 | 0 | 19.872 (n=22) | 0.64 (n=22) | - (n=0) |
| air_quality_aqi | persistence | 5 | 21 | 0 | 22.043 (n=21) | 0.52 (n=21) | - (n=0) |
| air_quality_aqi | persistence | 6 | 20 | 0 | 20.891 (n=20) | 0.60 (n=20) | - (n=0) |
| air_quality_aqi | persistence | 7 | 19 | 0 | 21.117 (n=19) | 0.58 (n=19) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 25 | 0 | 21.109 (n=25) | 0.60 (n=25) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 24 | 0 | 21.950 (n=24) | 0.58 (n=24) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 23 | 0 | 22.624 (n=23) | 0.57 (n=23) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 22 | 0 | 22.037 (n=22) | 0.55 (n=22) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 21 | 0 | 21.751 (n=21) | 0.57 (n=21) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 20 | 0 | 20.891 (n=20) | 0.60 (n=20) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 19 | 0 | 17.479 (n=19) | 0.63 (n=19) | - (n=0) |
| electricity_peak_mw | model | 1 | 23 | 0 | 2383.670 (n=23) | 0.83 (n=23) | 0.01 (n=23) |
| electricity_peak_mw | model | 2 | 23 | 0 | 2273.533 (n=23) | 0.78 (n=23) | 0.23 (n=23) |
| electricity_peak_mw | model | 3 | 22 | 0 | 2615.932 (n=22) | 0.86 (n=22) | 0.20 (n=22) |
| electricity_peak_mw | model | 4 | 21 | 0 | 2273.644 (n=21) | 0.90 (n=21) | 0.37 (n=21) |
| electricity_peak_mw | model | 5 | 20 | 0 | 2451.909 (n=20) | 0.85 (n=20) | 0.33 (n=20) |
| electricity_peak_mw | model | 6 | 19 | 0 | 3063.836 (n=19) | 0.89 (n=19) | 0.19 (n=19) |
| electricity_peak_mw | model | 7 | 18 | 0 | 3650.141 (n=18) | 0.78 (n=18) | 0.05 (n=18) |
| electricity_peak_mw | persistence | 1 | 23 | 0 | 2414.217 (n=23) | 0.83 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 23 | 0 | 2967.783 (n=23) | 0.87 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 22 | 0 | 3285.500 (n=22) | 0.82 (n=22) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 21 | 0 | 3598.048 (n=21) | 0.76 (n=21) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 20 | 0 | 3641.350 (n=20) | 0.85 (n=20) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 19 | 0 | 3776.947 (n=19) | 0.95 (n=19) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 18 | 0 | 3842.833 (n=18) | 1.00 (n=18) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 23 | 0 | 3567.609 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 23 | 0 | 3706.826 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 22 | 0 | 3640.818 (n=22) | 0.95 (n=22) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 21 | 0 | 3646.429 (n=21) | 0.95 (n=21) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 20 | 0 | 3789.250 (n=20) | 0.95 (n=20) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 19 | 0 | 3776.947 (n=19) | 0.95 (n=19) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 18 | 0 | 5150.167 (n=18) | 1.00 (n=18) | - (n=0) |
| river_discharge_cfs | model | 1 | 22 | 0 | 187.988 (n=22) | 0.82 (n=22) | -0.22 (n=22) |
| river_discharge_cfs | model | 2 | 21 | 0 | 233.230 (n=21) | 0.67 (n=21) | -0.23 (n=21) |
| river_discharge_cfs | model | 3 | 21 | 0 | 258.978 (n=21) | 0.81 (n=21) | -0.40 (n=21) |
| river_discharge_cfs | model | 4 | 20 | 0 | 262.791 (n=20) | 0.80 (n=20) | -0.32 (n=20) |
| river_discharge_cfs | model | 5 | 19 | 0 | 270.131 (n=19) | 0.89 (n=19) | -0.29 (n=19) |
| river_discharge_cfs | model | 6 | 18 | 0 | 270.724 (n=18) | 0.89 (n=18) | -0.32 (n=18) |
| river_discharge_cfs | model | 7 | 17 | 0 | 294.689 (n=17) | 0.88 (n=17) | -0.68 (n=17) |
| river_discharge_cfs | persistence | 1 | 22 | 0 | 154.718 (n=22) | 0.82 (n=22) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 21 | 0 | 190.207 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 21 | 0 | 184.465 (n=21) | 0.86 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 20 | 0 | 198.352 (n=20) | 0.85 (n=20) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 19 | 0 | 209.379 (n=19) | 0.84 (n=19) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 18 | 0 | 205.349 (n=18) | 0.78 (n=18) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 17 | 0 | 221.617 (n=17) | 0.88 (n=17) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 22 | 0 | 197.026 (n=22) | 0.82 (n=22) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 21 | 0 | 226.460 (n=21) | 0.71 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 21 | 0 | 226.998 (n=21) | 0.71 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 20 | 0 | 212.028 (n=20) | 0.75 (n=20) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 19 | 0 | 209.645 (n=19) | 0.74 (n=19) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 18 | 0 | 205.349 (n=18) | 0.78 (n=18) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 17 | 0 | 175.018 (n=17) | 1.00 (n=17) | - (n=0) |
<!-- results:end -->
