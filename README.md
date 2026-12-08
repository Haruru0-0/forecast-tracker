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
| weather_tmax | model | 1 | 31 | 0 | 3.504 (n=31) | 0.58 (n=31) | 0.17 (n=31) |
| weather_tmax | model | 2 | 30 | 0 | 4.216 (n=30) | 0.53 (n=30) | 0.03 (n=30) |
| weather_tmax | model | 3 | 29 | 0 | 4.350 (n=29) | 0.38 (n=29) | 0.09 (n=29) |
| weather_tmax | model | 4 | 28 | 0 | 4.472 (n=28) | 0.46 (n=28) | 0.12 (n=28) |
| weather_tmax | model | 5 | 27 | 0 | 4.155 (n=27) | 0.41 (n=27) | 0.16 (n=27) |
| weather_tmax | model | 6 | 27 | 0 | 4.416 (n=27) | 0.33 (n=27) | 0.06 (n=27) |
| weather_tmax | model | 7 | 26 | 0 | 4.141 (n=26) | 0.54 (n=26) | 0.14 (n=26) |
| weather_tmax | persistence | 1 | 31 | 0 | 4.245 (n=31) | 0.35 (n=31) | - (n=0) |
| weather_tmax | persistence | 2 | 30 | 0 | 4.787 (n=30) | 0.33 (n=30) | - (n=0) |
| weather_tmax | persistence | 3 | 29 | 0 | 5.421 (n=29) | 0.41 (n=29) | - (n=0) |
| weather_tmax | persistence | 4 | 28 | 0 | 5.489 (n=28) | 0.39 (n=28) | - (n=0) |
| weather_tmax | persistence | 5 | 27 | 0 | 4.974 (n=27) | 0.52 (n=27) | - (n=0) |
| weather_tmax | persistence | 6 | 27 | 0 | 4.685 (n=27) | 0.63 (n=27) | - (n=0) |
| weather_tmax | persistence | 7 | 26 | 0 | 4.819 (n=26) | 0.62 (n=26) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 31 | 0 | 4.394 (n=31) | 0.71 (n=31) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 30 | 0 | 4.337 (n=30) | 0.70 (n=30) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 29 | 0 | 4.779 (n=29) | 0.62 (n=29) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 28 | 0 | 5.075 (n=28) | 0.57 (n=28) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 27 | 0 | 5.107 (n=27) | 0.59 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 27 | 0 | 4.685 (n=27) | 0.63 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 26 | 0 | 4.950 (n=26) | 0.58 (n=26) | - (n=0) |
| air_quality_aqi | model | 1 | 33 | 0 | 13.363 (n=33) | 0.70 (n=33) | 0.22 (n=33) |
| air_quality_aqi | model | 2 | 32 | 0 | 13.101 (n=32) | 0.66 (n=32) | 0.31 (n=32) |
| air_quality_aqi | model | 3 | 31 | 0 | 13.678 (n=31) | 0.71 (n=31) | 0.28 (n=31) |
| air_quality_aqi | model | 4 | 30 | 0 | 12.905 (n=30) | 0.63 (n=30) | 0.29 (n=30) |
| air_quality_aqi | model | 5 | 29 | 0 | 10.940 (n=29) | 0.76 (n=29) | 0.43 (n=29) |
| air_quality_aqi | model | 6 | 29 | 0 | 9.914 (n=29) | 0.79 (n=29) | 0.45 (n=29) |
| air_quality_aqi | model | 7 | 28 | 0 | 12.434 (n=28) | 0.71 (n=28) | 0.29 (n=28) |
| air_quality_aqi | persistence | 1 | 33 | 0 | 17.238 (n=33) | 0.61 (n=33) | - (n=0) |
| air_quality_aqi | persistence | 2 | 32 | 0 | 18.852 (n=32) | 0.66 (n=32) | - (n=0) |
| air_quality_aqi | persistence | 3 | 31 | 0 | 18.952 (n=31) | 0.65 (n=31) | - (n=0) |
| air_quality_aqi | persistence | 4 | 30 | 0 | 18.152 (n=30) | 0.70 (n=30) | - (n=0) |
| air_quality_aqi | persistence | 5 | 29 | 0 | 19.334 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 6 | 29 | 0 | 18.104 (n=29) | 0.72 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 7 | 28 | 0 | 19.094 (n=28) | 0.61 (n=28) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 33 | 0 | 19.119 (n=33) | 0.70 (n=33) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 32 | 0 | 19.714 (n=32) | 0.69 (n=32) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 31 | 0 | 19.937 (n=31) | 0.68 (n=31) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 30 | 0 | 19.028 (n=30) | 0.67 (n=30) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 29 | 0 | 19.324 (n=29) | 0.69 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 29 | 0 | 18.104 (n=29) | 0.72 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 28 | 0 | 17.624 (n=28) | 0.61 (n=28) | - (n=0) |
| electricity_peak_mw | model | 1 | 30 | 0 | 2266.460 (n=30) | 0.87 (n=30) | 0.16 (n=30) |
| electricity_peak_mw | model | 2 | 29 | 0 | 2312.282 (n=29) | 0.83 (n=29) | 0.23 (n=29) |
| electricity_peak_mw | model | 3 | 28 | 0 | 2626.781 (n=28) | 0.89 (n=28) | 0.17 (n=28) |
| electricity_peak_mw | model | 4 | 28 | 0 | 2070.916 (n=28) | 0.93 (n=28) | 0.35 (n=28) |
| electricity_peak_mw | model | 5 | 27 | 0 | 2257.262 (n=27) | 0.85 (n=27) | 0.34 (n=27) |
| electricity_peak_mw | model | 6 | 27 | 0 | 2576.927 (n=27) | 0.93 (n=27) | 0.24 (n=27) |
| electricity_peak_mw | model | 7 | 26 | 0 | 3183.713 (n=26) | 0.85 (n=26) | 0.07 (n=26) |
| electricity_peak_mw | persistence | 1 | 30 | 0 | 2692.000 (n=30) | 0.80 (n=30) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 29 | 0 | 3001.448 (n=29) | 0.90 (n=29) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 28 | 0 | 3176.071 (n=28) | 0.82 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 28 | 0 | 3499.893 (n=28) | 0.79 (n=28) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 27 | 0 | 3401.481 (n=27) | 0.85 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 27 | 0 | 3384.815 (n=27) | 0.93 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 26 | 0 | 3421.577 (n=26) | 0.96 (n=26) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 30 | 0 | 3347.867 (n=30) | 0.93 (n=30) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 29 | 0 | 3463.897 (n=29) | 0.97 (n=29) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 28 | 0 | 3687.679 (n=28) | 0.93 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 28 | 0 | 3206.393 (n=28) | 0.96 (n=28) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 27 | 0 | 3626.296 (n=27) | 0.93 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 27 | 0 | 3384.815 (n=27) | 0.93 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 26 | 0 | 4326.577 (n=26) | 0.92 (n=26) | - (n=0) |
| river_discharge_cfs | model | 1 | 28 | 0 | 159.954 (n=28) | 0.86 (n=28) | -0.24 (n=28) |
| river_discharge_cfs | model | 2 | 27 | 0 | 196.700 (n=27) | 0.74 (n=27) | -0.30 (n=27) |
| river_discharge_cfs | model | 3 | 26 | 0 | 229.151 (n=26) | 0.81 (n=26) | -0.39 (n=26) |
| river_discharge_cfs | model | 4 | 26 | 0 | 241.418 (n=26) | 0.77 (n=26) | -0.29 (n=26) |
| river_discharge_cfs | model | 5 | 26 | 0 | 256.586 (n=26) | 0.81 (n=26) | -0.28 (n=26) |
| river_discharge_cfs | model | 6 | 26 | 0 | 268.191 (n=26) | 0.77 (n=26) | -0.30 (n=26) |
| river_discharge_cfs | model | 7 | 25 | 0 | 278.328 (n=25) | 0.76 (n=25) | -0.25 (n=25) |
| river_discharge_cfs | persistence | 1 | 28 | 0 | 129.305 (n=28) | 0.86 (n=28) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 27 | 0 | 151.588 (n=27) | 0.85 (n=27) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 26 | 0 | 164.938 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 26 | 0 | 186.998 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 26 | 0 | 200.911 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 26 | 0 | 206.517 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 25 | 0 | 222.495 (n=25) | 0.84 (n=25) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 28 | 0 | 184.538 (n=28) | 0.86 (n=28) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 27 | 0 | 195.336 (n=27) | 0.78 (n=27) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 26 | 0 | 201.822 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 26 | 0 | 201.123 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 26 | 0 | 204.043 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 26 | 0 | 206.517 (n=26) | 0.81 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 25 | 0 | 237.720 (n=25) | 1.00 (n=25) | - (n=0) |
<!-- results:end -->
