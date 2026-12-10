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
| weather_tmax | model | 1 | 33 | 0 | 3.615 (n=33) | 0.55 (n=33) | 0.19 (n=33) |
| weather_tmax | model | 2 | 32 | 0 | 4.273 (n=32) | 0.50 (n=32) | 0.03 (n=32) |
| weather_tmax | model | 3 | 31 | 0 | 4.309 (n=31) | 0.42 (n=31) | 0.11 (n=31) |
| weather_tmax | model | 4 | 30 | 0 | 4.477 (n=30) | 0.50 (n=30) | 0.12 (n=30) |
| weather_tmax | model | 5 | 29 | 0 | 4.118 (n=29) | 0.45 (n=29) | 0.20 (n=29) |
| weather_tmax | model | 6 | 28 | 0 | 4.465 (n=28) | 0.32 (n=28) | 0.07 (n=28) |
| weather_tmax | model | 7 | 27 | 0 | 4.082 (n=27) | 0.56 (n=27) | 0.16 (n=27) |
| weather_tmax | persistence | 1 | 33 | 0 | 4.648 (n=33) | 0.33 (n=33) | - (n=0) |
| weather_tmax | persistence | 2 | 32 | 0 | 5.262 (n=32) | 0.31 (n=32) | - (n=0) |
| weather_tmax | persistence | 3 | 31 | 0 | 5.852 (n=31) | 0.39 (n=31) | - (n=0) |
| weather_tmax | persistence | 4 | 30 | 0 | 5.767 (n=30) | 0.37 (n=30) | - (n=0) |
| weather_tmax | persistence | 5 | 29 | 0 | 5.166 (n=29) | 0.48 (n=29) | - (n=0) |
| weather_tmax | persistence | 6 | 28 | 0 | 4.800 (n=28) | 0.61 (n=28) | - (n=0) |
| weather_tmax | persistence | 7 | 27 | 0 | 4.859 (n=27) | 0.59 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 33 | 0 | 4.464 (n=33) | 0.70 (n=33) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 32 | 0 | 4.413 (n=32) | 0.69 (n=32) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 31 | 0 | 4.829 (n=31) | 0.61 (n=31) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 30 | 0 | 5.107 (n=30) | 0.57 (n=30) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 29 | 0 | 5.138 (n=29) | 0.59 (n=29) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 28 | 0 | 4.800 (n=28) | 0.61 (n=28) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 27 | 0 | 4.833 (n=27) | 0.59 (n=27) | - (n=0) |
| air_quality_aqi | model | 1 | 35 | 0 | 13.311 (n=35) | 0.71 (n=35) | 0.23 (n=35) |
| air_quality_aqi | model | 2 | 34 | 0 | 13.178 (n=34) | 0.68 (n=34) | 0.27 (n=34) |
| air_quality_aqi | model | 3 | 33 | 0 | 13.767 (n=33) | 0.73 (n=33) | 0.26 (n=33) |
| air_quality_aqi | model | 4 | 32 | 0 | 13.077 (n=32) | 0.66 (n=32) | 0.28 (n=32) |
| air_quality_aqi | model | 5 | 31 | 0 | 11.379 (n=31) | 0.74 (n=31) | 0.38 (n=31) |
| air_quality_aqi | model | 6 | 30 | 0 | 10.080 (n=30) | 0.80 (n=30) | 0.43 (n=30) |
| air_quality_aqi | model | 7 | 29 | 0 | 12.396 (n=29) | 0.72 (n=29) | 0.30 (n=29) |
| air_quality_aqi | persistence | 1 | 35 | 0 | 17.214 (n=35) | 0.63 (n=35) | - (n=0) |
| air_quality_aqi | persistence | 2 | 34 | 0 | 18.166 (n=34) | 0.68 (n=34) | - (n=0) |
| air_quality_aqi | persistence | 3 | 33 | 0 | 18.628 (n=33) | 0.67 (n=33) | - (n=0) |
| air_quality_aqi | persistence | 4 | 32 | 0 | 18.054 (n=32) | 0.72 (n=32) | - (n=0) |
| air_quality_aqi | persistence | 5 | 31 | 0 | 18.938 (n=31) | 0.65 (n=31) | - (n=0) |
| air_quality_aqi | persistence | 6 | 30 | 0 | 17.581 (n=30) | 0.73 (n=30) | - (n=0) |
| air_quality_aqi | persistence | 7 | 29 | 0 | 18.692 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 35 | 0 | 18.235 (n=35) | 0.71 (n=35) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 34 | 0 | 18.769 (n=34) | 0.71 (n=34) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 33 | 0 | 18.950 (n=33) | 0.70 (n=33) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 32 | 0 | 18.067 (n=32) | 0.69 (n=32) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 31 | 0 | 18.312 (n=31) | 0.71 (n=31) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 30 | 0 | 17.581 (n=30) | 0.73 (n=30) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 29 | 0 | 17.652 (n=29) | 0.62 (n=29) | - (n=0) |
| electricity_peak_mw | model | 1 | 32 | 0 | 2337.359 (n=32) | 0.84 (n=32) | 0.15 (n=32) |
| electricity_peak_mw | model | 2 | 31 | 0 | 2289.024 (n=31) | 0.84 (n=31) | 0.21 (n=31) |
| electricity_peak_mw | model | 3 | 30 | 0 | 2623.719 (n=30) | 0.87 (n=30) | 0.14 (n=30) |
| electricity_peak_mw | model | 4 | 29 | 0 | 2000.488 (n=29) | 0.93 (n=29) | 0.37 (n=29) |
| electricity_peak_mw | model | 5 | 28 | 0 | 2217.311 (n=28) | 0.86 (n=28) | 0.33 (n=28) |
| electricity_peak_mw | model | 6 | 28 | 0 | 2545.630 (n=28) | 0.93 (n=28) | 0.24 (n=28) |
| electricity_peak_mw | model | 7 | 27 | 0 | 3158.507 (n=27) | 0.85 (n=27) | 0.06 (n=27) |
| electricity_peak_mw | persistence | 1 | 32 | 0 | 2763.969 (n=32) | 0.78 (n=32) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 31 | 0 | 2890.903 (n=31) | 0.90 (n=31) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 30 | 0 | 3065.400 (n=30) | 0.83 (n=30) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 29 | 0 | 3439.448 (n=29) | 0.79 (n=29) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 28 | 0 | 3314.071 (n=28) | 0.86 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 28 | 0 | 3352.071 (n=28) | 0.93 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 27 | 0 | 3348.000 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 32 | 0 | 3371.281 (n=32) | 0.94 (n=32) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 31 | 0 | 3480.581 (n=31) | 0.97 (n=31) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 30 | 0 | 3690.000 (n=30) | 0.93 (n=30) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 29 | 0 | 3180.931 (n=29) | 0.97 (n=29) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 28 | 0 | 3674.536 (n=28) | 0.93 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 28 | 0 | 3352.071 (n=28) | 0.93 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 27 | 0 | 4184.444 (n=27) | 0.93 (n=27) | - (n=0) |
| river_discharge_cfs | model | 1 | 30 | 0 | 173.075 (n=30) | 0.83 (n=30) | -0.30 (n=30) |
| river_discharge_cfs | model | 2 | 29 | 0 | 220.301 (n=29) | 0.69 (n=29) | -0.39 (n=29) |
| river_discharge_cfs | model | 3 | 28 | 0 | 246.401 (n=28) | 0.75 (n=28) | -0.42 (n=28) |
| river_discharge_cfs | model | 4 | 27 | 0 | 243.973 (n=27) | 0.78 (n=27) | -0.28 (n=27) |
| river_discharge_cfs | model | 5 | 26 | 0 | 256.586 (n=26) | 0.81 (n=26) | -0.28 (n=26) |
| river_discharge_cfs | model | 6 | 26 | 0 | 268.191 (n=26) | 0.77 (n=26) | -0.30 (n=26) |
| river_discharge_cfs | model | 7 | 26 | 0 | 269.029 (n=26) | 0.77 (n=26) | -0.22 (n=26) |
| river_discharge_cfs | persistence | 1 | 30 | 0 | 133.319 (n=30) | 0.80 (n=30) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 29 | 0 | 157.934 (n=29) | 0.83 (n=29) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 28 | 0 | 173.485 (n=28) | 0.79 (n=28) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 27 | 0 | 190.647 (n=27) | 0.78 (n=27) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 26 | 0 | 200.911 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 26 | 0 | 206.517 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 26 | 0 | 219.918 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 30 | 0 | 181.007 (n=30) | 0.87 (n=30) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 29 | 0 | 190.938 (n=29) | 0.79 (n=29) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 28 | 0 | 196.804 (n=28) | 0.79 (n=28) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 27 | 0 | 197.237 (n=27) | 0.78 (n=27) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 26 | 0 | 204.043 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 26 | 0 | 206.517 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 26 | 0 | 233.874 (n=26) | 1.00 (n=26) | - (n=0) |
<!-- results:end -->
