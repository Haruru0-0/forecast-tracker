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
| weather_tmax | model | 1 | 47 | 0 | 3.598 (n=47) | 0.60 (n=47) | 0.21 (n=47) |
| weather_tmax | model | 2 | 46 | 0 | 4.197 (n=46) | 0.54 (n=46) | 0.11 (n=46) |
| weather_tmax | model | 3 | 45 | 0 | 4.368 (n=45) | 0.44 (n=45) | 0.15 (n=45) |
| weather_tmax | model | 4 | 44 | 0 | 4.394 (n=44) | 0.52 (n=44) | 0.18 (n=44) |
| weather_tmax | model | 5 | 43 | 0 | 4.347 (n=43) | 0.49 (n=43) | 0.18 (n=43) |
| weather_tmax | model | 6 | 42 | 0 | 4.833 (n=42) | 0.38 (n=42) | 0.05 (n=42) |
| weather_tmax | model | 7 | 41 | 0 | 4.697 (n=41) | 0.49 (n=41) | 0.08 (n=41) |
| weather_tmax | persistence | 1 | 47 | 0 | 4.568 (n=47) | 0.34 (n=47) | - (n=0) |
| weather_tmax | persistence | 2 | 46 | 0 | 5.272 (n=46) | 0.35 (n=46) | - (n=0) |
| weather_tmax | persistence | 3 | 45 | 0 | 5.693 (n=45) | 0.42 (n=45) | - (n=0) |
| weather_tmax | persistence | 4 | 44 | 0 | 5.698 (n=44) | 0.45 (n=44) | - (n=0) |
| weather_tmax | persistence | 5 | 43 | 0 | 5.370 (n=43) | 0.47 (n=43) | - (n=0) |
| weather_tmax | persistence | 6 | 42 | 0 | 5.069 (n=42) | 0.57 (n=42) | - (n=0) |
| weather_tmax | persistence | 7 | 41 | 0 | 5.102 (n=41) | 0.61 (n=41) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 47 | 0 | 4.768 (n=47) | 0.68 (n=47) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 46 | 0 | 4.698 (n=46) | 0.67 (n=46) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 45 | 0 | 5.124 (n=45) | 0.60 (n=45) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 44 | 0 | 5.341 (n=44) | 0.59 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 43 | 0 | 5.279 (n=43) | 0.58 (n=43) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 42 | 0 | 5.671 (n=42) | 0.50 (n=42) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 41 | 0 | 5.173 (n=41) | 0.54 (n=41) | - (n=0) |
| air_quality_aqi | model | 1 | 49 | 0 | 14.676 (n=49) | 0.71 (n=49) | 0.21 (n=49) |
| air_quality_aqi | model | 2 | 48 | 0 | 15.417 (n=48) | 0.65 (n=48) | 0.21 (n=48) |
| air_quality_aqi | model | 3 | 47 | 0 | 16.014 (n=47) | 0.70 (n=47) | 0.19 (n=47) |
| air_quality_aqi | model | 4 | 46 | 0 | 14.225 (n=46) | 0.70 (n=46) | 0.26 (n=46) |
| air_quality_aqi | model | 5 | 45 | 0 | 12.987 (n=45) | 0.73 (n=45) | 0.33 (n=45) |
| air_quality_aqi | model | 6 | 44 | 0 | 12.512 (n=44) | 0.80 (n=44) | 0.31 (n=44) |
| air_quality_aqi | model | 7 | 43 | 0 | 14.144 (n=43) | 0.72 (n=43) | 0.18 (n=43) |
| air_quality_aqi | persistence | 1 | 49 | 0 | 19.824 (n=49) | 0.59 (n=49) | - (n=0) |
| air_quality_aqi | persistence | 2 | 48 | 0 | 21.967 (n=48) | 0.60 (n=48) | - (n=0) |
| air_quality_aqi | persistence | 3 | 47 | 0 | 22.021 (n=47) | 0.62 (n=47) | - (n=0) |
| air_quality_aqi | persistence | 4 | 46 | 0 | 20.315 (n=46) | 0.70 (n=46) | - (n=0) |
| air_quality_aqi | persistence | 5 | 45 | 0 | 20.419 (n=45) | 0.64 (n=45) | - (n=0) |
| air_quality_aqi | persistence | 6 | 44 | 0 | 18.371 (n=44) | 0.73 (n=44) | - (n=0) |
| air_quality_aqi | persistence | 7 | 43 | 0 | 17.187 (n=43) | 0.70 (n=43) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 49 | 0 | 18.637 (n=49) | 0.73 (n=49) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 48 | 0 | 19.440 (n=48) | 0.71 (n=48) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 47 | 0 | 19.857 (n=47) | 0.70 (n=47) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 46 | 0 | 19.111 (n=46) | 0.70 (n=46) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 45 | 0 | 19.462 (n=45) | 0.71 (n=45) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 44 | 0 | 18.223 (n=44) | 0.70 (n=44) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 43 | 0 | 19.449 (n=43) | 0.56 (n=43) | - (n=0) |
| electricity_peak_mw | model | 1 | 46 | 0 | 2560.924 (n=46) | 0.85 (n=46) | 0.13 (n=46) |
| electricity_peak_mw | model | 2 | 45 | 0 | 2435.132 (n=45) | 0.87 (n=45) | 0.29 (n=45) |
| electricity_peak_mw | model | 3 | 44 | 0 | 2948.576 (n=44) | 0.86 (n=44) | 0.18 (n=44) |
| electricity_peak_mw | model | 4 | 43 | 0 | 2496.313 (n=43) | 0.88 (n=43) | 0.31 (n=43) |
| electricity_peak_mw | model | 5 | 42 | 0 | 2688.780 (n=42) | 0.86 (n=42) | 0.25 (n=42) |
| electricity_peak_mw | model | 6 | 41 | 0 | 2859.606 (n=41) | 0.93 (n=41) | 0.18 (n=41) |
| electricity_peak_mw | model | 7 | 40 | 0 | 3164.386 (n=40) | 0.85 (n=40) | 0.10 (n=40) |
| electricity_peak_mw | persistence | 1 | 46 | 0 | 2943.739 (n=46) | 0.78 (n=46) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 45 | 0 | 3440.289 (n=45) | 0.80 (n=45) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 44 | 0 | 3579.455 (n=44) | 0.77 (n=44) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 43 | 0 | 3850.302 (n=43) | 0.74 (n=43) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 42 | 0 | 3566.214 (n=42) | 0.83 (n=42) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 41 | 0 | 3477.976 (n=41) | 0.93 (n=41) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 40 | 0 | 3521.675 (n=40) | 0.90 (n=40) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 46 | 0 | 3783.065 (n=46) | 0.91 (n=46) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 45 | 0 | 3831.933 (n=45) | 0.93 (n=45) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 44 | 0 | 3905.568 (n=44) | 0.89 (n=44) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 43 | 0 | 3627.163 (n=43) | 0.91 (n=43) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 42 | 0 | 3901.881 (n=42) | 0.88 (n=42) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 41 | 0 | 3480.878 (n=41) | 0.90 (n=41) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 40 | 0 | 3829.850 (n=40) | 0.88 (n=40) | - (n=0) |
| river_discharge_cfs | model | 1 | 38 | 1 | 215.122 (n=38) | 0.76 (n=38) | -0.40 (n=38) |
| river_discharge_cfs | model | 2 | 38 | 0 | 258.909 (n=38) | 0.66 (n=38) | -0.31 (n=38) |
| river_discharge_cfs | model | 3 | 36 | 1 | 289.208 (n=36) | 0.67 (n=36) | -0.33 (n=36) |
| river_discharge_cfs | model | 4 | 34 | 2 | 305.830 (n=34) | 0.68 (n=34) | -0.45 (n=34) |
| river_discharge_cfs | model | 5 | 33 | 2 | 319.535 (n=33) | 0.67 (n=33) | -0.49 (n=33) |
| river_discharge_cfs | model | 6 | 34 | 1 | 342.905 (n=34) | 0.65 (n=34) | -0.52 (n=34) |
| river_discharge_cfs | model | 7 | 33 | 1 | 314.152 (n=33) | 0.70 (n=33) | -0.45 (n=33) |
| river_discharge_cfs | persistence | 1 | 38 | 1 | 153.674 (n=38) | 0.74 (n=38) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 38 | 0 | 198.193 (n=38) | 0.71 (n=38) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 36 | 1 | 216.832 (n=36) | 0.69 (n=36) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 34 | 2 | 210.665 (n=34) | 0.71 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 33 | 2 | 214.498 (n=33) | 0.67 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 34 | 1 | 225.385 (n=34) | 0.76 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 33 | 1 | 216.288 (n=33) | 0.82 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 38 | 1 | 198.182 (n=38) | 0.84 (n=38) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 38 | 0 | 206.734 (n=38) | 0.76 (n=38) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 36 | 1 | 221.580 (n=36) | 0.72 (n=36) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 34 | 2 | 211.588 (n=34) | 0.74 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 33 | 2 | 223.714 (n=33) | 0.73 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 34 | 1 | 253.257 (n=34) | 0.74 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 33 | 1 | 239.799 (n=33) | 0.97 (n=33) | - (n=0) |
<!-- results:end -->
