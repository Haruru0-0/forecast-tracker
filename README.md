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
| weather_tmax | model | 1 | 50 | 0 | 3.961 (n=50) | 0.56 (n=50) | 0.17 (n=50) |
| weather_tmax | model | 2 | 49 | 0 | 4.554 (n=49) | 0.53 (n=49) | 0.03 (n=49) |
| weather_tmax | model | 3 | 48 | 0 | 4.646 (n=48) | 0.44 (n=48) | 0.09 (n=48) |
| weather_tmax | model | 4 | 47 | 0 | 4.651 (n=47) | 0.51 (n=47) | 0.12 (n=47) |
| weather_tmax | model | 5 | 46 | 0 | 4.543 (n=46) | 0.48 (n=46) | 0.13 (n=46) |
| weather_tmax | model | 6 | 45 | 0 | 5.020 (n=45) | 0.38 (n=45) | 0.00 (n=45) |
| weather_tmax | model | 7 | 44 | 0 | 4.939 (n=44) | 0.48 (n=44) | 0.03 (n=44) |
| weather_tmax | persistence | 1 | 50 | 0 | 4.980 (n=50) | 0.32 (n=50) | - (n=0) |
| weather_tmax | persistence | 2 | 49 | 0 | 5.343 (n=49) | 0.35 (n=49) | - (n=0) |
| weather_tmax | persistence | 3 | 48 | 0 | 5.606 (n=48) | 0.44 (n=48) | - (n=0) |
| weather_tmax | persistence | 4 | 47 | 0 | 5.564 (n=47) | 0.49 (n=47) | - (n=0) |
| weather_tmax | persistence | 5 | 46 | 0 | 5.346 (n=46) | 0.46 (n=46) | - (n=0) |
| weather_tmax | persistence | 6 | 45 | 0 | 5.033 (n=45) | 0.58 (n=45) | - (n=0) |
| weather_tmax | persistence | 7 | 44 | 0 | 5.082 (n=44) | 0.59 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 50 | 0 | 4.756 (n=50) | 0.68 (n=50) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 49 | 0 | 4.690 (n=49) | 0.67 (n=49) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 48 | 0 | 5.090 (n=48) | 0.60 (n=48) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 47 | 0 | 5.291 (n=47) | 0.60 (n=47) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 46 | 0 | 5.233 (n=46) | 0.59 (n=46) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 45 | 0 | 5.596 (n=45) | 0.51 (n=45) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 44 | 0 | 5.150 (n=44) | 0.55 (n=44) | - (n=0) |
| air_quality_aqi | model | 1 | 53 | 0 | 14.594 (n=53) | 0.72 (n=53) | 0.24 (n=53) |
| air_quality_aqi | model | 2 | 52 | 0 | 14.960 (n=52) | 0.67 (n=52) | 0.25 (n=52) |
| air_quality_aqi | model | 3 | 51 | 0 | 15.875 (n=51) | 0.69 (n=51) | 0.22 (n=51) |
| air_quality_aqi | model | 4 | 50 | 0 | 14.745 (n=50) | 0.68 (n=50) | 0.25 (n=50) |
| air_quality_aqi | model | 5 | 49 | 0 | 12.539 (n=49) | 0.76 (n=49) | 0.38 (n=49) |
| air_quality_aqi | model | 6 | 48 | 0 | 12.946 (n=48) | 0.79 (n=48) | 0.32 (n=48) |
| air_quality_aqi | model | 7 | 47 | 0 | 14.403 (n=47) | 0.72 (n=47) | 0.22 (n=47) |
| air_quality_aqi | persistence | 1 | 53 | 0 | 19.844 (n=53) | 0.58 (n=53) | - (n=0) |
| air_quality_aqi | persistence | 2 | 52 | 0 | 21.346 (n=52) | 0.62 (n=52) | - (n=0) |
| air_quality_aqi | persistence | 3 | 51 | 0 | 21.424 (n=51) | 0.63 (n=51) | - (n=0) |
| air_quality_aqi | persistence | 4 | 50 | 0 | 20.389 (n=50) | 0.70 (n=50) | - (n=0) |
| air_quality_aqi | persistence | 5 | 49 | 0 | 20.636 (n=49) | 0.65 (n=49) | - (n=0) |
| air_quality_aqi | persistence | 6 | 48 | 0 | 19.079 (n=48) | 0.71 (n=48) | - (n=0) |
| air_quality_aqi | persistence | 7 | 47 | 0 | 18.432 (n=47) | 0.70 (n=47) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 53 | 0 | 19.259 (n=53) | 0.72 (n=53) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 52 | 0 | 20.012 (n=52) | 0.69 (n=52) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 51 | 0 | 20.407 (n=51) | 0.69 (n=51) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 50 | 0 | 19.732 (n=50) | 0.68 (n=50) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 49 | 0 | 20.068 (n=49) | 0.69 (n=49) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 48 | 0 | 18.944 (n=48) | 0.69 (n=48) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 47 | 0 | 19.195 (n=47) | 0.55 (n=47) | - (n=0) |
| electricity_peak_mw | model | 1 | 50 | 0 | 2785.077 (n=50) | 0.84 (n=50) | 0.17 (n=50) |
| electricity_peak_mw | model | 2 | 49 | 0 | 2705.209 (n=49) | 0.84 (n=49) | 0.29 (n=49) |
| electricity_peak_mw | model | 3 | 48 | 0 | 3103.132 (n=48) | 0.83 (n=48) | 0.19 (n=48) |
| electricity_peak_mw | model | 4 | 47 | 0 | 2620.354 (n=47) | 0.85 (n=47) | 0.27 (n=47) |
| electricity_peak_mw | model | 5 | 46 | 0 | 2806.515 (n=46) | 0.83 (n=46) | 0.18 (n=46) |
| electricity_peak_mw | model | 6 | 45 | 0 | 3002.848 (n=45) | 0.89 (n=45) | 0.13 (n=45) |
| electricity_peak_mw | model | 7 | 44 | 0 | 3321.631 (n=44) | 0.82 (n=44) | 0.07 (n=44) |
| electricity_peak_mw | persistence | 1 | 50 | 0 | 3345.180 (n=50) | 0.74 (n=50) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 49 | 0 | 3866.592 (n=49) | 0.73 (n=49) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 48 | 0 | 3853.667 (n=48) | 0.75 (n=48) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 47 | 0 | 3897.489 (n=47) | 0.74 (n=47) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 46 | 0 | 3438.196 (n=46) | 0.85 (n=46) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 45 | 0 | 3465.356 (n=45) | 0.93 (n=45) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 44 | 0 | 3577.455 (n=44) | 0.91 (n=44) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 50 | 0 | 3747.300 (n=50) | 0.92 (n=50) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 49 | 0 | 3791.449 (n=49) | 0.94 (n=49) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 48 | 0 | 3858.104 (n=48) | 0.90 (n=48) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 47 | 0 | 3602.383 (n=47) | 0.91 (n=47) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 46 | 0 | 3852.674 (n=46) | 0.89 (n=46) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 45 | 0 | 3468.000 (n=45) | 0.91 (n=45) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 44 | 0 | 3796.727 (n=44) | 0.86 (n=44) | - (n=0) |
| river_discharge_cfs | model | 1 | 42 | 1 | 207.800 (n=42) | 0.79 (n=42) | -0.33 (n=42) |
| river_discharge_cfs | model | 2 | 42 | 0 | 249.863 (n=42) | 0.69 (n=42) | -0.22 (n=42) |
| river_discharge_cfs | model | 3 | 40 | 1 | 286.560 (n=40) | 0.68 (n=40) | -0.22 (n=40) |
| river_discharge_cfs | model | 4 | 38 | 2 | 312.120 (n=38) | 0.66 (n=38) | -0.27 (n=38) |
| river_discharge_cfs | model | 5 | 37 | 2 | 337.755 (n=37) | 0.65 (n=37) | -0.34 (n=37) |
| river_discharge_cfs | model | 6 | 37 | 1 | 352.964 (n=37) | 0.62 (n=37) | -0.39 (n=37) |
| river_discharge_cfs | model | 7 | 36 | 1 | 318.978 (n=36) | 0.67 (n=36) | -0.32 (n=36) |
| river_discharge_cfs | persistence | 1 | 42 | 1 | 156.221 (n=42) | 0.71 (n=42) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 42 | 0 | 204.517 (n=42) | 0.69 (n=42) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 40 | 1 | 235.072 (n=40) | 0.68 (n=40) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 38 | 2 | 245.668 (n=38) | 0.66 (n=38) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 37 | 2 | 252.582 (n=37) | 0.62 (n=37) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 37 | 1 | 253.327 (n=37) | 0.73 (n=37) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 36 | 1 | 241.635 (n=36) | 0.75 (n=36) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 42 | 1 | 239.903 (n=42) | 0.79 (n=42) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 42 | 0 | 247.640 (n=42) | 0.71 (n=42) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 40 | 1 | 263.048 (n=40) | 0.68 (n=40) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 38 | 2 | 256.290 (n=38) | 0.68 (n=38) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 37 | 2 | 268.312 (n=37) | 0.68 (n=37) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 37 | 1 | 278.939 (n=37) | 0.70 (n=37) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 36 | 1 | 271.702 (n=36) | 0.92 (n=36) | - (n=0) |
<!-- results:end -->
