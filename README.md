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
| weather_tmax | model | 1 | 22 | 0 | 3.806 (n=22) | 0.59 (n=22) | 0.09 (n=22) |
| weather_tmax | model | 2 | 21 | 0 | 4.683 (n=21) | 0.48 (n=21) | -0.14 (n=21) |
| weather_tmax | model | 3 | 20 | 0 | 5.066 (n=20) | 0.30 (n=20) | -0.08 (n=20) |
| weather_tmax | model | 4 | 19 | 0 | 4.831 (n=19) | 0.47 (n=19) | -0.03 (n=19) |
| weather_tmax | model | 5 | 18 | 0 | 4.272 (n=18) | 0.39 (n=18) | 0.01 (n=18) |
| weather_tmax | model | 6 | 17 | 0 | 4.764 (n=17) | 0.29 (n=17) | -0.26 (n=17) |
| weather_tmax | model | 7 | 17 | 0 | 4.765 (n=17) | 0.41 (n=17) | -0.42 (n=17) |
| weather_tmax | persistence | 1 | 22 | 0 | 4.168 (n=22) | 0.32 (n=22) | - (n=0) |
| weather_tmax | persistence | 2 | 21 | 0 | 4.967 (n=21) | 0.29 (n=21) | - (n=0) |
| weather_tmax | persistence | 3 | 20 | 0 | 5.680 (n=20) | 0.35 (n=20) | - (n=0) |
| weather_tmax | persistence | 4 | 19 | 0 | 5.032 (n=19) | 0.47 (n=19) | - (n=0) |
| weather_tmax | persistence | 5 | 18 | 0 | 4.306 (n=18) | 0.67 (n=18) | - (n=0) |
| weather_tmax | persistence | 6 | 17 | 0 | 3.794 (n=17) | 0.71 (n=17) | - (n=0) |
| weather_tmax | persistence | 7 | 17 | 0 | 3.347 (n=17) | 0.76 (n=17) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 22 | 0 | 4.182 (n=22) | 0.73 (n=22) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 21 | 0 | 4.090 (n=21) | 0.71 (n=21) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 20 | 0 | 4.680 (n=20) | 0.65 (n=20) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 19 | 0 | 4.684 (n=19) | 0.63 (n=19) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 18 | 0 | 4.756 (n=18) | 0.67 (n=18) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 17 | 0 | 3.794 (n=17) | 0.71 (n=17) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 17 | 0 | 5.988 (n=17) | 0.53 (n=17) | - (n=0) |
| air_quality_aqi | model | 1 | 24 | 0 | 13.344 (n=24) | 0.75 (n=24) | 0.28 (n=24) |
| air_quality_aqi | model | 2 | 23 | 0 | 14.278 (n=23) | 0.61 (n=23) | 0.36 (n=23) |
| air_quality_aqi | model | 3 | 22 | 0 | 14.858 (n=22) | 0.64 (n=22) | 0.34 (n=22) |
| air_quality_aqi | model | 4 | 21 | 0 | 13.612 (n=21) | 0.57 (n=21) | 0.32 (n=21) |
| air_quality_aqi | model | 5 | 20 | 0 | 11.520 (n=20) | 0.70 (n=20) | 0.46 (n=20) |
| air_quality_aqi | model | 6 | 19 | 0 | 10.042 (n=19) | 0.74 (n=19) | 0.53 (n=19) |
| air_quality_aqi | model | 7 | 18 | 0 | 12.361 (n=18) | 0.67 (n=18) | 0.31 (n=18) |
| air_quality_aqi | persistence | 1 | 24 | 0 | 18.593 (n=24) | 0.54 (n=24) | - (n=0) |
| air_quality_aqi | persistence | 2 | 23 | 0 | 22.169 (n=23) | 0.52 (n=23) | - (n=0) |
| air_quality_aqi | persistence | 3 | 22 | 0 | 22.651 (n=22) | 0.50 (n=22) | - (n=0) |
| air_quality_aqi | persistence | 4 | 21 | 0 | 20.142 (n=21) | 0.62 (n=21) | - (n=0) |
| air_quality_aqi | persistence | 5 | 20 | 0 | 21.424 (n=20) | 0.55 (n=20) | - (n=0) |
| air_quality_aqi | persistence | 6 | 19 | 0 | 21.593 (n=19) | 0.58 (n=19) | - (n=0) |
| air_quality_aqi | persistence | 7 | 18 | 0 | 22.078 (n=18) | 0.56 (n=18) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 24 | 0 | 21.674 (n=24) | 0.58 (n=24) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 23 | 0 | 22.577 (n=23) | 0.57 (n=23) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 22 | 0 | 23.310 (n=22) | 0.55 (n=22) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 21 | 0 | 22.727 (n=21) | 0.52 (n=21) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 20 | 0 | 22.461 (n=20) | 0.55 (n=20) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 19 | 0 | 21.593 (n=19) | 0.58 (n=19) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 18 | 0 | 17.913 (n=18) | 0.61 (n=18) | - (n=0) |
| electricity_peak_mw | model | 1 | 23 | 0 | 2383.670 (n=23) | 0.83 (n=23) | 0.01 (n=23) |
| electricity_peak_mw | model | 2 | 22 | 0 | 2368.751 (n=22) | 0.77 (n=22) | 0.20 (n=22) |
| electricity_peak_mw | model | 3 | 21 | 0 | 2705.583 (n=21) | 0.86 (n=21) | 0.20 (n=21) |
| electricity_peak_mw | model | 4 | 20 | 0 | 2348.226 (n=20) | 0.90 (n=20) | 0.36 (n=20) |
| electricity_peak_mw | model | 5 | 19 | 0 | 2459.453 (n=19) | 0.84 (n=19) | 0.33 (n=19) |
| electricity_peak_mw | model | 6 | 18 | 0 | 3168.042 (n=18) | 0.89 (n=18) | 0.19 (n=18) |
| electricity_peak_mw | model | 7 | 17 | 0 | 3826.315 (n=17) | 0.76 (n=17) | 0.03 (n=17) |
| electricity_peak_mw | persistence | 1 | 23 | 0 | 2414.217 (n=23) | 0.83 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 22 | 0 | 2973.727 (n=22) | 0.86 (n=22) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 21 | 0 | 3379.714 (n=21) | 0.81 (n=21) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 20 | 0 | 3686.400 (n=20) | 0.75 (n=20) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 19 | 0 | 3697.158 (n=19) | 0.84 (n=19) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 18 | 0 | 3897.444 (n=18) | 0.94 (n=18) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 17 | 0 | 3944.529 (n=17) | 1.00 (n=17) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 23 | 0 | 3567.609 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 22 | 0 | 3802.227 (n=22) | 0.95 (n=22) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 21 | 0 | 3737.619 (n=21) | 0.95 (n=21) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 20 | 0 | 3748.350 (n=20) | 0.95 (n=20) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 19 | 0 | 3904.053 (n=19) | 0.95 (n=19) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 18 | 0 | 3897.444 (n=18) | 0.94 (n=18) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 17 | 0 | 5369.765 (n=17) | 1.00 (n=17) | - (n=0) |
| river_discharge_cfs | model | 1 | 21 | 0 | 196.093 (n=21) | 0.81 (n=21) | -0.21 (n=21) |
| river_discharge_cfs | model | 2 | 21 | 0 | 233.230 (n=21) | 0.67 (n=21) | -0.23 (n=21) |
| river_discharge_cfs | model | 3 | 20 | 0 | 269.679 (n=20) | 0.80 (n=20) | -0.40 (n=20) |
| river_discharge_cfs | model | 4 | 19 | 0 | 272.310 (n=19) | 0.79 (n=19) | -0.33 (n=19) |
| river_discharge_cfs | model | 5 | 18 | 0 | 274.967 (n=18) | 0.89 (n=18) | -0.28 (n=18) |
| river_discharge_cfs | model | 6 | 17 | 0 | 268.232 (n=17) | 0.88 (n=17) | -0.28 (n=17) |
| river_discharge_cfs | model | 7 | 16 | 0 | 289.629 (n=16) | 0.88 (n=16) | -0.60 (n=16) |
| river_discharge_cfs | persistence | 1 | 21 | 0 | 161.767 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 21 | 0 | 190.207 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 20 | 0 | 192.039 (n=20) | 0.85 (n=20) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 19 | 0 | 205.514 (n=19) | 0.84 (n=19) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 18 | 0 | 215.532 (n=18) | 0.83 (n=18) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 17 | 0 | 209.905 (n=17) | 0.76 (n=17) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 16 | 0 | 223.028 (n=16) | 0.88 (n=16) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 21 | 0 | 200.317 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 21 | 0 | 226.460 (n=21) | 0.71 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 20 | 0 | 231.954 (n=20) | 0.70 (n=20) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 19 | 0 | 216.457 (n=19) | 0.74 (n=19) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 18 | 0 | 214.186 (n=18) | 0.72 (n=18) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 17 | 0 | 209.905 (n=17) | 0.76 (n=17) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 16 | 0 | 181.111 (n=16) | 1.00 (n=16) | - (n=0) |
<!-- results:end -->
