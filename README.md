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
| weather_tmax | model | 1 | 52 | 0 | 3.954 (n=52) | 0.58 (n=52) | 0.15 (n=52) |
| weather_tmax | model | 2 | 51 | 0 | 4.473 (n=51) | 0.55 (n=51) | 0.03 (n=51) |
| weather_tmax | model | 3 | 50 | 0 | 4.698 (n=50) | 0.44 (n=50) | 0.06 (n=50) |
| weather_tmax | model | 4 | 49 | 0 | 4.741 (n=49) | 0.51 (n=49) | 0.09 (n=49) |
| weather_tmax | model | 5 | 48 | 0 | 4.640 (n=48) | 0.46 (n=48) | 0.10 (n=48) |
| weather_tmax | model | 6 | 47 | 0 | 5.007 (n=47) | 0.40 (n=47) | -0.02 (n=47) |
| weather_tmax | model | 7 | 46 | 0 | 4.978 (n=46) | 0.48 (n=46) | -0.02 (n=46) |
| weather_tmax | persistence | 1 | 52 | 0 | 4.913 (n=52) | 0.35 (n=52) | - (n=0) |
| weather_tmax | persistence | 2 | 51 | 0 | 5.312 (n=51) | 0.35 (n=51) | - (n=0) |
| weather_tmax | persistence | 3 | 50 | 0 | 5.642 (n=50) | 0.44 (n=50) | - (n=0) |
| weather_tmax | persistence | 4 | 49 | 0 | 5.602 (n=49) | 0.51 (n=49) | - (n=0) |
| weather_tmax | persistence | 5 | 48 | 0 | 5.335 (n=48) | 0.48 (n=48) | - (n=0) |
| weather_tmax | persistence | 6 | 47 | 0 | 4.909 (n=47) | 0.60 (n=47) | - (n=0) |
| weather_tmax | persistence | 7 | 46 | 0 | 4.867 (n=46) | 0.61 (n=46) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 52 | 0 | 4.679 (n=52) | 0.69 (n=52) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 51 | 0 | 4.614 (n=51) | 0.69 (n=51) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 50 | 0 | 4.996 (n=50) | 0.62 (n=50) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 49 | 0 | 5.188 (n=49) | 0.61 (n=49) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 48 | 0 | 5.129 (n=48) | 0.60 (n=48) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 47 | 0 | 5.447 (n=47) | 0.53 (n=47) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 46 | 0 | 5.126 (n=46) | 0.54 (n=46) | - (n=0) |
| air_quality_aqi | model | 1 | 54 | 0 | 14.453 (n=54) | 0.72 (n=54) | 0.24 (n=54) |
| air_quality_aqi | model | 2 | 53 | 0 | 14.820 (n=53) | 0.68 (n=53) | 0.25 (n=53) |
| air_quality_aqi | model | 3 | 52 | 0 | 15.631 (n=52) | 0.69 (n=52) | 0.22 (n=52) |
| air_quality_aqi | model | 4 | 51 | 0 | 14.769 (n=51) | 0.67 (n=51) | 0.24 (n=51) |
| air_quality_aqi | model | 5 | 50 | 0 | 12.369 (n=50) | 0.76 (n=50) | 0.37 (n=50) |
| air_quality_aqi | model | 6 | 49 | 0 | 12.756 (n=49) | 0.80 (n=49) | 0.31 (n=49) |
| air_quality_aqi | model | 7 | 48 | 0 | 14.107 (n=48) | 0.73 (n=48) | 0.23 (n=48) |
| air_quality_aqi | persistence | 1 | 54 | 0 | 19.523 (n=54) | 0.59 (n=54) | - (n=0) |
| air_quality_aqi | persistence | 2 | 53 | 0 | 21.339 (n=53) | 0.62 (n=53) | - (n=0) |
| air_quality_aqi | persistence | 3 | 52 | 0 | 21.223 (n=52) | 0.63 (n=52) | - (n=0) |
| air_quality_aqi | persistence | 4 | 51 | 0 | 20.203 (n=51) | 0.71 (n=51) | - (n=0) |
| air_quality_aqi | persistence | 5 | 50 | 0 | 20.331 (n=50) | 0.66 (n=50) | - (n=0) |
| air_quality_aqi | persistence | 6 | 49 | 0 | 18.733 (n=49) | 0.71 (n=49) | - (n=0) |
| air_quality_aqi | persistence | 7 | 48 | 0 | 18.408 (n=48) | 0.71 (n=48) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 54 | 0 | 18.941 (n=54) | 0.72 (n=54) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 53 | 0 | 19.673 (n=53) | 0.70 (n=53) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 52 | 0 | 20.055 (n=52) | 0.69 (n=52) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 51 | 0 | 19.386 (n=51) | 0.69 (n=51) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 50 | 0 | 19.708 (n=50) | 0.70 (n=50) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 49 | 0 | 18.600 (n=49) | 0.69 (n=49) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 48 | 0 | 19.167 (n=48) | 0.56 (n=48) | - (n=0) |
| electricity_peak_mw | model | 1 | 51 | 0 | 2830.078 (n=51) | 0.84 (n=51) | 0.18 (n=51) |
| electricity_peak_mw | model | 2 | 50 | 0 | 2680.848 (n=50) | 0.84 (n=50) | 0.30 (n=50) |
| electricity_peak_mw | model | 3 | 49 | 0 | 3086.768 (n=49) | 0.84 (n=49) | 0.19 (n=49) |
| electricity_peak_mw | model | 4 | 48 | 0 | 2636.093 (n=48) | 0.85 (n=48) | 0.29 (n=48) |
| electricity_peak_mw | model | 5 | 47 | 0 | 2892.640 (n=47) | 0.81 (n=47) | 0.18 (n=47) |
| electricity_peak_mw | model | 6 | 46 | 0 | 3037.551 (n=46) | 0.89 (n=46) | 0.15 (n=46) |
| electricity_peak_mw | model | 7 | 45 | 0 | 3359.313 (n=45) | 0.82 (n=45) | 0.10 (n=45) |
| electricity_peak_mw | persistence | 1 | 51 | 0 | 3459.529 (n=51) | 0.73 (n=51) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 50 | 0 | 3804.460 (n=50) | 0.74 (n=50) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 49 | 0 | 3800.000 (n=49) | 0.76 (n=49) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 48 | 0 | 3865.042 (n=48) | 0.75 (n=48) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 47 | 0 | 3536.511 (n=47) | 0.83 (n=47) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 46 | 0 | 3569.217 (n=46) | 0.91 (n=46) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 45 | 0 | 3724.000 (n=45) | 0.89 (n=45) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 51 | 0 | 3835.451 (n=51) | 0.90 (n=51) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 50 | 0 | 3880.480 (n=50) | 0.92 (n=50) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 49 | 0 | 3947.592 (n=49) | 0.88 (n=49) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 48 | 0 | 3699.062 (n=48) | 0.90 (n=48) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 47 | 0 | 3946.085 (n=47) | 0.87 (n=47) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 46 | 0 | 3571.804 (n=46) | 0.89 (n=46) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 45 | 0 | 3749.756 (n=45) | 0.87 (n=45) | - (n=0) |
| river_discharge_cfs | model | 1 | 43 | 1 | 208.785 (n=43) | 0.79 (n=43) | -0.27 (n=43) |
| river_discharge_cfs | model | 2 | 43 | 0 | 247.975 (n=43) | 0.70 (n=43) | -0.16 (n=43) |
| river_discharge_cfs | model | 3 | 41 | 1 | 284.193 (n=41) | 0.68 (n=41) | -0.15 (n=41) |
| river_discharge_cfs | model | 4 | 39 | 2 | 305.030 (n=39) | 0.67 (n=39) | -0.20 (n=39) |
| river_discharge_cfs | model | 5 | 38 | 2 | 333.217 (n=38) | 0.66 (n=38) | -0.27 (n=38) |
| river_discharge_cfs | model | 6 | 38 | 1 | 349.028 (n=38) | 0.63 (n=38) | -0.39 (n=38) |
| river_discharge_cfs | model | 7 | 37 | 1 | 319.802 (n=37) | 0.68 (n=37) | -0.35 (n=37) |
| river_discharge_cfs | persistence | 1 | 43 | 1 | 164.085 (n=43) | 0.70 (n=43) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 43 | 0 | 214.234 (n=43) | 0.67 (n=43) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 41 | 1 | 246.505 (n=41) | 0.66 (n=41) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 39 | 2 | 253.546 (n=39) | 0.64 (n=39) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 38 | 2 | 261.684 (n=38) | 0.61 (n=38) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 38 | 1 | 250.522 (n=38) | 0.74 (n=38) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 37 | 1 | 236.333 (n=37) | 0.76 (n=37) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 43 | 1 | 237.736 (n=43) | 0.79 (n=43) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 43 | 0 | 245.294 (n=43) | 0.72 (n=43) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 41 | 1 | 260.211 (n=41) | 0.68 (n=41) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 39 | 2 | 253.480 (n=39) | 0.69 (n=39) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 38 | 2 | 265.113 (n=38) | 0.68 (n=38) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 38 | 1 | 275.460 (n=38) | 0.71 (n=38) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 37 | 1 | 269.350 (n=37) | 0.92 (n=37) | - (n=0) |
<!-- results:end -->
