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
| weather_tmax | model | 1 | 48 | 0 | 3.847 (n=48) | 0.58 (n=48) | 0.19 (n=48) |
| weather_tmax | model | 2 | 47 | 0 | 4.431 (n=47) | 0.53 (n=47) | 0.07 (n=47) |
| weather_tmax | model | 3 | 46 | 0 | 4.567 (n=46) | 0.43 (n=46) | 0.12 (n=46) |
| weather_tmax | model | 4 | 45 | 0 | 4.594 (n=45) | 0.51 (n=45) | 0.15 (n=45) |
| weather_tmax | model | 5 | 44 | 0 | 4.537 (n=44) | 0.48 (n=44) | 0.15 (n=44) |
| weather_tmax | model | 6 | 43 | 0 | 5.031 (n=43) | 0.37 (n=43) | 0.01 (n=43) |
| weather_tmax | model | 7 | 42 | 0 | 4.920 (n=42) | 0.48 (n=42) | 0.05 (n=42) |
| weather_tmax | persistence | 1 | 48 | 0 | 4.758 (n=48) | 0.33 (n=48) | - (n=0) |
| weather_tmax | persistence | 2 | 47 | 0 | 5.379 (n=47) | 0.34 (n=47) | - (n=0) |
| weather_tmax | persistence | 3 | 46 | 0 | 5.715 (n=46) | 0.41 (n=46) | - (n=0) |
| weather_tmax | persistence | 4 | 45 | 0 | 5.736 (n=45) | 0.47 (n=45) | - (n=0) |
| weather_tmax | persistence | 5 | 44 | 0 | 5.414 (n=44) | 0.45 (n=44) | - (n=0) |
| weather_tmax | persistence | 6 | 43 | 0 | 5.107 (n=43) | 0.58 (n=43) | - (n=0) |
| weather_tmax | persistence | 7 | 42 | 0 | 5.171 (n=42) | 0.60 (n=42) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 48 | 0 | 4.810 (n=48) | 0.69 (n=48) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 47 | 0 | 4.743 (n=47) | 0.68 (n=47) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 46 | 0 | 5.161 (n=46) | 0.61 (n=46) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 45 | 0 | 5.373 (n=45) | 0.60 (n=45) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 44 | 0 | 5.314 (n=44) | 0.59 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 43 | 0 | 5.695 (n=43) | 0.51 (n=43) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 42 | 0 | 5.276 (n=42) | 0.52 (n=42) | - (n=0) |
| air_quality_aqi | model | 1 | 50 | 0 | 14.460 (n=50) | 0.72 (n=50) | 0.21 (n=50) |
| air_quality_aqi | model | 2 | 49 | 0 | 15.267 (n=49) | 0.65 (n=49) | 0.20 (n=49) |
| air_quality_aqi | model | 3 | 48 | 0 | 16.007 (n=48) | 0.69 (n=48) | 0.18 (n=48) |
| air_quality_aqi | model | 4 | 47 | 0 | 14.870 (n=47) | 0.68 (n=47) | 0.21 (n=47) |
| air_quality_aqi | model | 5 | 46 | 0 | 12.956 (n=46) | 0.74 (n=46) | 0.32 (n=46) |
| air_quality_aqi | model | 6 | 45 | 0 | 12.579 (n=45) | 0.80 (n=45) | 0.30 (n=45) |
| air_quality_aqi | model | 7 | 44 | 0 | 14.118 (n=44) | 0.73 (n=44) | 0.18 (n=44) |
| air_quality_aqi | persistence | 1 | 50 | 0 | 19.540 (n=50) | 0.60 (n=50) | - (n=0) |
| air_quality_aqi | persistence | 2 | 49 | 0 | 21.786 (n=49) | 0.61 (n=49) | - (n=0) |
| air_quality_aqi | persistence | 3 | 48 | 0 | 22.151 (n=48) | 0.60 (n=48) | - (n=0) |
| air_quality_aqi | persistence | 4 | 47 | 0 | 21.539 (n=47) | 0.68 (n=47) | - (n=0) |
| air_quality_aqi | persistence | 5 | 46 | 0 | 20.439 (n=46) | 0.65 (n=46) | - (n=0) |
| air_quality_aqi | persistence | 6 | 45 | 0 | 18.116 (n=45) | 0.73 (n=45) | - (n=0) |
| air_quality_aqi | persistence | 7 | 44 | 0 | 17.232 (n=44) | 0.70 (n=44) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 50 | 0 | 18.403 (n=50) | 0.74 (n=50) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 49 | 0 | 19.184 (n=49) | 0.71 (n=49) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 48 | 0 | 19.587 (n=48) | 0.71 (n=48) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 47 | 0 | 18.851 (n=47) | 0.70 (n=47) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 46 | 0 | 19.190 (n=46) | 0.72 (n=46) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 45 | 0 | 17.972 (n=45) | 0.71 (n=45) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 44 | 0 | 19.845 (n=44) | 0.55 (n=44) | - (n=0) |
| electricity_peak_mw | model | 1 | 47 | 0 | 2694.529 (n=47) | 0.83 (n=47) | 0.12 (n=47) |
| electricity_peak_mw | model | 2 | 46 | 0 | 2526.502 (n=46) | 0.85 (n=46) | 0.29 (n=46) |
| electricity_peak_mw | model | 3 | 45 | 0 | 3061.124 (n=45) | 0.84 (n=45) | 0.18 (n=45) |
| electricity_peak_mw | model | 4 | 44 | 0 | 2621.265 (n=44) | 0.86 (n=44) | 0.28 (n=44) |
| electricity_peak_mw | model | 5 | 43 | 0 | 2783.179 (n=43) | 0.84 (n=43) | 0.21 (n=43) |
| electricity_peak_mw | model | 6 | 42 | 0 | 2964.421 (n=42) | 0.90 (n=42) | 0.16 (n=42) |
| electricity_peak_mw | model | 7 | 41 | 0 | 3271.296 (n=41) | 0.83 (n=41) | 0.05 (n=41) |
| electricity_peak_mw | persistence | 1 | 47 | 0 | 3078.617 (n=47) | 0.77 (n=47) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 46 | 0 | 3571.304 (n=46) | 0.78 (n=46) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 45 | 0 | 3753.156 (n=45) | 0.76 (n=45) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 44 | 0 | 3888.000 (n=44) | 0.75 (n=44) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 43 | 0 | 3536.209 (n=43) | 0.84 (n=43) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 42 | 0 | 3508.762 (n=42) | 0.93 (n=42) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 41 | 0 | 3438.000 (n=41) | 0.90 (n=41) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 47 | 0 | 3804.085 (n=47) | 0.91 (n=47) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 46 | 0 | 3852.348 (n=46) | 0.93 (n=46) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 45 | 0 | 3924.800 (n=45) | 0.89 (n=45) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 44 | 0 | 3653.159 (n=44) | 0.91 (n=44) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 43 | 0 | 3922.093 (n=43) | 0.88 (n=43) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 42 | 0 | 3511.595 (n=42) | 0.90 (n=42) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 41 | 0 | 3892.049 (n=41) | 0.85 (n=41) | - (n=0) |
| river_discharge_cfs | model | 1 | 39 | 1 | 213.149 (n=39) | 0.77 (n=39) | -0.40 (n=39) |
| river_discharge_cfs | model | 2 | 39 | 0 | 260.746 (n=39) | 0.67 (n=39) | -0.26 (n=39) |
| river_discharge_cfs | model | 3 | 37 | 1 | 297.757 (n=37) | 0.65 (n=37) | -0.29 (n=37) |
| river_discharge_cfs | model | 4 | 35 | 2 | 314.577 (n=35) | 0.66 (n=35) | -0.38 (n=35) |
| river_discharge_cfs | model | 5 | 34 | 2 | 327.597 (n=34) | 0.65 (n=34) | -0.41 (n=34) |
| river_discharge_cfs | model | 6 | 34 | 1 | 342.905 (n=34) | 0.65 (n=34) | -0.52 (n=34) |
| river_discharge_cfs | model | 7 | 34 | 1 | 318.825 (n=34) | 0.68 (n=34) | -0.42 (n=34) |
| river_discharge_cfs | persistence | 1 | 39 | 1 | 152.435 (n=39) | 0.74 (n=39) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 39 | 0 | 207.396 (n=39) | 0.69 (n=39) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 37 | 1 | 231.222 (n=37) | 0.68 (n=37) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 35 | 2 | 228.754 (n=35) | 0.69 (n=35) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 34 | 2 | 232.505 (n=34) | 0.65 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 34 | 1 | 225.385 (n=34) | 0.76 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 34 | 1 | 225.196 (n=34) | 0.79 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 39 | 1 | 214.510 (n=39) | 0.82 (n=39) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 39 | 0 | 222.843 (n=39) | 0.74 (n=39) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 37 | 1 | 238.159 (n=37) | 0.70 (n=37) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 35 | 2 | 229.400 (n=35) | 0.71 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 34 | 2 | 241.693 (n=34) | 0.71 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 34 | 1 | 253.257 (n=34) | 0.74 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 34 | 1 | 257.305 (n=34) | 0.94 (n=34) | - (n=0) |
<!-- results:end -->
