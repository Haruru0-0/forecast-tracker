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
| weather_tmax | model | 1 | 27 | 0 | 3.663 (n=27) | 0.56 (n=27) | 0.11 (n=27) |
| weather_tmax | model | 2 | 27 | 0 | 4.373 (n=27) | 0.52 (n=27) | -0.02 (n=27) |
| weather_tmax | model | 3 | 26 | 0 | 4.490 (n=26) | 0.38 (n=26) | 0.06 (n=26) |
| weather_tmax | model | 4 | 25 | 0 | 4.434 (n=25) | 0.48 (n=25) | 0.07 (n=25) |
| weather_tmax | model | 5 | 24 | 0 | 4.027 (n=24) | 0.46 (n=24) | 0.16 (n=24) |
| weather_tmax | model | 6 | 23 | 0 | 4.343 (n=23) | 0.35 (n=23) | -0.03 (n=23) |
| weather_tmax | model | 7 | 22 | 0 | 4.217 (n=22) | 0.50 (n=22) | -0.06 (n=22) |
| weather_tmax | persistence | 1 | 27 | 0 | 4.430 (n=27) | 0.30 (n=27) | - (n=0) |
| weather_tmax | persistence | 2 | 27 | 0 | 4.926 (n=27) | 0.30 (n=27) | - (n=0) |
| weather_tmax | persistence | 3 | 26 | 0 | 5.696 (n=26) | 0.35 (n=26) | - (n=0) |
| weather_tmax | persistence | 4 | 25 | 0 | 5.704 (n=25) | 0.36 (n=25) | - (n=0) |
| weather_tmax | persistence | 5 | 24 | 0 | 4.812 (n=24) | 0.58 (n=24) | - (n=0) |
| weather_tmax | persistence | 6 | 23 | 0 | 4.213 (n=23) | 0.70 (n=23) | - (n=0) |
| weather_tmax | persistence | 7 | 22 | 0 | 3.982 (n=22) | 0.68 (n=22) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 27 | 0 | 4.133 (n=27) | 0.74 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 27 | 0 | 4.300 (n=27) | 0.70 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 26 | 0 | 4.762 (n=26) | 0.62 (n=26) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 25 | 0 | 4.768 (n=25) | 0.60 (n=25) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 24 | 0 | 4.825 (n=24) | 0.62 (n=24) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 23 | 0 | 4.213 (n=23) | 0.70 (n=23) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 22 | 0 | 5.409 (n=22) | 0.55 (n=22) | - (n=0) |
| air_quality_aqi | model | 1 | 29 | 0 | 13.707 (n=29) | 0.72 (n=29) | 0.26 (n=29) |
| air_quality_aqi | model | 2 | 29 | 0 | 13.466 (n=29) | 0.62 (n=29) | 0.32 (n=29) |
| air_quality_aqi | model | 3 | 28 | 0 | 14.402 (n=28) | 0.68 (n=28) | 0.29 (n=28) |
| air_quality_aqi | model | 4 | 27 | 0 | 13.266 (n=27) | 0.63 (n=27) | 0.28 (n=27) |
| air_quality_aqi | model | 5 | 26 | 0 | 11.485 (n=26) | 0.73 (n=26) | 0.42 (n=26) |
| air_quality_aqi | model | 6 | 25 | 0 | 10.278 (n=25) | 0.76 (n=25) | 0.47 (n=25) |
| air_quality_aqi | model | 7 | 24 | 0 | 13.036 (n=24) | 0.71 (n=24) | 0.23 (n=24) |
| air_quality_aqi | persistence | 1 | 29 | 0 | 18.501 (n=29) | 0.55 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 2 | 29 | 0 | 19.933 (n=29) | 0.62 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 3 | 28 | 0 | 20.175 (n=28) | 0.61 (n=28) | - (n=0) |
| air_quality_aqi | persistence | 4 | 27 | 0 | 18.450 (n=27) | 0.70 (n=27) | - (n=0) |
| air_quality_aqi | persistence | 5 | 26 | 0 | 19.926 (n=26) | 0.62 (n=26) | - (n=0) |
| air_quality_aqi | persistence | 6 | 25 | 0 | 19.504 (n=25) | 0.68 (n=25) | - (n=0) |
| air_quality_aqi | persistence | 7 | 24 | 0 | 20.699 (n=24) | 0.58 (n=24) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 29 | 0 | 20.466 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 29 | 0 | 20.573 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 28 | 0 | 21.077 (n=28) | 0.64 (n=28) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 27 | 0 | 20.541 (n=27) | 0.63 (n=27) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 26 | 0 | 20.252 (n=26) | 0.65 (n=26) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 25 | 0 | 19.504 (n=25) | 0.68 (n=25) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 24 | 0 | 16.971 (n=24) | 0.62 (n=24) | - (n=0) |
| electricity_peak_mw | model | 1 | 27 | 0 | 2306.438 (n=27) | 0.85 (n=27) | 0.17 (n=27) |
| electricity_peak_mw | model | 2 | 27 | 0 | 2176.404 (n=27) | 0.81 (n=27) | 0.29 (n=27) |
| electricity_peak_mw | model | 3 | 26 | 0 | 2640.644 (n=26) | 0.88 (n=26) | 0.18 (n=26) |
| electricity_peak_mw | model | 4 | 25 | 0 | 2271.160 (n=25) | 0.92 (n=25) | 0.34 (n=25) |
| electricity_peak_mw | model | 5 | 24 | 0 | 2339.664 (n=24) | 0.88 (n=24) | 0.31 (n=24) |
| electricity_peak_mw | model | 6 | 23 | 0 | 2819.212 (n=23) | 0.91 (n=23) | 0.21 (n=23) |
| electricity_peak_mw | model | 7 | 23 | 0 | 3300.996 (n=23) | 0.83 (n=23) | 0.09 (n=23) |
| electricity_peak_mw | persistence | 1 | 27 | 0 | 2792.000 (n=27) | 0.78 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 27 | 0 | 3070.444 (n=27) | 0.89 (n=27) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 26 | 0 | 3225.500 (n=26) | 0.81 (n=26) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 25 | 0 | 3487.520 (n=25) | 0.80 (n=25) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 24 | 0 | 3385.250 (n=24) | 0.88 (n=24) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 23 | 0 | 3561.478 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 23 | 0 | 3625.000 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 27 | 0 | 3415.074 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 27 | 0 | 3671.296 (n=27) | 0.96 (n=27) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 26 | 0 | 3657.962 (n=26) | 0.96 (n=26) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 25 | 0 | 3461.600 (n=25) | 0.96 (n=25) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 24 | 0 | 3688.125 (n=24) | 0.96 (n=24) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 23 | 0 | 3561.478 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 23 | 0 | 4548.739 (n=23) | 0.96 (n=23) | - (n=0) |
| river_discharge_cfs | model | 1 | 26 | 0 | 165.643 (n=26) | 0.85 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 2 | 26 | 0 | 196.450 (n=26) | 0.73 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 3 | 25 | 0 | 222.462 (n=25) | 0.84 (n=25) | -0.42 (n=25) |
| river_discharge_cfs | model | 4 | 24 | 0 | 225.963 (n=24) | 0.83 (n=24) | -0.35 (n=24) |
| river_discharge_cfs | model | 5 | 23 | 0 | 241.621 (n=23) | 0.91 (n=23) | -0.36 (n=23) |
| river_discharge_cfs | model | 6 | 22 | 0 | 253.904 (n=22) | 0.91 (n=22) | -0.44 (n=22) |
| river_discharge_cfs | model | 7 | 21 | 0 | 275.614 (n=21) | 0.90 (n=21) | -0.43 (n=21) |
| river_discharge_cfs | persistence | 1 | 26 | 0 | 131.937 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 26 | 0 | 155.538 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 25 | 0 | 156.340 (n=25) | 0.88 (n=25) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 24 | 0 | 167.724 (n=24) | 0.88 (n=24) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 23 | 0 | 177.130 (n=23) | 0.87 (n=23) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 22 | 0 | 176.125 (n=22) | 0.82 (n=22) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 21 | 0 | 193.294 (n=21) | 0.90 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 26 | 0 | 173.872 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 26 | 0 | 190.118 (n=26) | 0.77 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 25 | 0 | 194.139 (n=25) | 0.76 (n=25) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 24 | 0 | 182.538 (n=24) | 0.79 (n=24) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 23 | 0 | 180.063 (n=23) | 0.78 (n=23) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 22 | 0 | 176.125 (n=22) | 0.82 (n=22) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 21 | 0 | 234.381 (n=21) | 1.00 (n=21) | - (n=0) |
<!-- results:end -->
