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
| weather_tmax | model | 2 | 26 | 0 | 4.461 (n=26) | 0.50 (n=26) | -0.10 (n=26) |
| weather_tmax | model | 3 | 25 | 0 | 4.467 (n=25) | 0.40 (n=25) | 0.01 (n=25) |
| weather_tmax | model | 4 | 24 | 0 | 4.423 (n=24) | 0.50 (n=24) | 0.02 (n=24) |
| weather_tmax | model | 5 | 23 | 0 | 4.038 (n=23) | 0.43 (n=23) | 0.11 (n=23) |
| weather_tmax | model | 6 | 22 | 0 | 4.335 (n=22) | 0.36 (n=22) | -0.12 (n=22) |
| weather_tmax | model | 7 | 21 | 0 | 4.264 (n=21) | 0.48 (n=21) | -0.17 (n=21) |
| weather_tmax | persistence | 1 | 27 | 0 | 4.430 (n=27) | 0.30 (n=27) | - (n=0) |
| weather_tmax | persistence | 2 | 26 | 0 | 4.977 (n=26) | 0.31 (n=26) | - (n=0) |
| weather_tmax | persistence | 3 | 25 | 0 | 5.828 (n=25) | 0.32 (n=25) | - (n=0) |
| weather_tmax | persistence | 4 | 24 | 0 | 5.588 (n=24) | 0.38 (n=24) | - (n=0) |
| weather_tmax | persistence | 5 | 23 | 0 | 4.517 (n=23) | 0.61 (n=23) | - (n=0) |
| weather_tmax | persistence | 6 | 22 | 0 | 3.873 (n=22) | 0.73 (n=22) | - (n=0) |
| weather_tmax | persistence | 7 | 21 | 0 | 3.657 (n=21) | 0.71 (n=21) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 27 | 0 | 4.133 (n=27) | 0.74 (n=27) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 26 | 0 | 4.058 (n=26) | 0.73 (n=26) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 25 | 0 | 4.528 (n=25) | 0.64 (n=25) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 24 | 0 | 4.525 (n=24) | 0.62 (n=24) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 23 | 0 | 4.574 (n=23) | 0.65 (n=23) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 22 | 0 | 3.873 (n=22) | 0.73 (n=22) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 21 | 0 | 5.543 (n=21) | 0.52 (n=21) | - (n=0) |
| air_quality_aqi | model | 1 | 29 | 0 | 13.707 (n=29) | 0.72 (n=29) | 0.26 (n=29) |
| air_quality_aqi | model | 2 | 28 | 0 | 13.489 (n=28) | 0.61 (n=28) | 0.33 (n=28) |
| air_quality_aqi | model | 3 | 27 | 0 | 14.444 (n=27) | 0.67 (n=27) | 0.29 (n=27) |
| air_quality_aqi | model | 4 | 26 | 0 | 13.512 (n=26) | 0.62 (n=26) | 0.29 (n=26) |
| air_quality_aqi | model | 5 | 25 | 0 | 11.597 (n=25) | 0.72 (n=25) | 0.43 (n=25) |
| air_quality_aqi | model | 6 | 24 | 0 | 10.255 (n=24) | 0.75 (n=24) | 0.49 (n=24) |
| air_quality_aqi | model | 7 | 23 | 0 | 13.236 (n=23) | 0.70 (n=23) | 0.24 (n=23) |
| air_quality_aqi | persistence | 1 | 29 | 0 | 18.501 (n=29) | 0.55 (n=29) | - (n=0) |
| air_quality_aqi | persistence | 2 | 28 | 0 | 20.260 (n=28) | 0.61 (n=28) | - (n=0) |
| air_quality_aqi | persistence | 3 | 27 | 0 | 20.296 (n=27) | 0.59 (n=27) | - (n=0) |
| air_quality_aqi | persistence | 4 | 26 | 0 | 19.010 (n=26) | 0.69 (n=26) | - (n=0) |
| air_quality_aqi | persistence | 5 | 25 | 0 | 20.209 (n=25) | 0.60 (n=25) | - (n=0) |
| air_quality_aqi | persistence | 6 | 24 | 0 | 20.150 (n=24) | 0.67 (n=24) | - (n=0) |
| air_quality_aqi | persistence | 7 | 23 | 0 | 21.379 (n=23) | 0.57 (n=23) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 29 | 0 | 20.466 (n=29) | 0.66 (n=29) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 28 | 0 | 21.164 (n=28) | 0.64 (n=28) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 27 | 0 | 21.709 (n=27) | 0.63 (n=27) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 26 | 0 | 21.177 (n=26) | 0.62 (n=26) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 25 | 0 | 20.902 (n=25) | 0.64 (n=25) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 24 | 0 | 20.150 (n=24) | 0.67 (n=24) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 23 | 0 | 17.303 (n=23) | 0.61 (n=23) | - (n=0) |
| electricity_peak_mw | model | 1 | 26 | 0 | 2338.882 (n=26) | 0.85 (n=26) | 0.17 (n=26) |
| electricity_peak_mw | model | 2 | 25 | 0 | 2104.519 (n=25) | 0.80 (n=25) | 0.32 (n=25) |
| electricity_peak_mw | model | 3 | 24 | 0 | 2587.899 (n=24) | 0.88 (n=24) | 0.23 (n=24) |
| electricity_peak_mw | model | 4 | 23 | 0 | 2174.532 (n=23) | 0.91 (n=23) | 0.36 (n=23) |
| electricity_peak_mw | model | 5 | 23 | 0 | 2367.624 (n=23) | 0.87 (n=23) | 0.30 (n=23) |
| electricity_peak_mw | model | 6 | 22 | 0 | 2860.283 (n=22) | 0.91 (n=22) | 0.21 (n=22) |
| electricity_peak_mw | model | 7 | 21 | 0 | 3461.280 (n=21) | 0.81 (n=21) | 0.07 (n=21) |
| electricity_peak_mw | persistence | 1 | 26 | 0 | 2807.500 (n=26) | 0.77 (n=26) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 25 | 0 | 3097.560 (n=25) | 0.88 (n=25) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 24 | 0 | 3360.542 (n=24) | 0.79 (n=24) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 23 | 0 | 3629.826 (n=23) | 0.78 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 23 | 0 | 3365.565 (n=23) | 0.87 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 22 | 0 | 3600.591 (n=22) | 0.95 (n=22) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 21 | 0 | 3715.476 (n=21) | 0.95 (n=21) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 26 | 0 | 3442.538 (n=26) | 0.96 (n=26) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 25 | 0 | 3645.800 (n=25) | 0.96 (n=25) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 24 | 0 | 3630.292 (n=24) | 0.96 (n=24) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 23 | 0 | 3415.652 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 23 | 0 | 3618.957 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 22 | 0 | 3600.591 (n=22) | 0.95 (n=22) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 21 | 0 | 4791.286 (n=21) | 0.95 (n=21) | - (n=0) |
| river_discharge_cfs | model | 1 | 26 | 0 | 165.643 (n=26) | 0.85 (n=26) | -0.26 (n=26) |
| river_discharge_cfs | model | 2 | 25 | 0 | 202.248 (n=25) | 0.72 (n=25) | -0.25 (n=25) |
| river_discharge_cfs | model | 3 | 24 | 0 | 231.002 (n=24) | 0.83 (n=24) | -0.42 (n=24) |
| river_discharge_cfs | model | 4 | 23 | 0 | 235.309 (n=23) | 0.83 (n=23) | -0.35 (n=23) |
| river_discharge_cfs | model | 5 | 22 | 0 | 250.756 (n=22) | 0.91 (n=22) | -0.36 (n=22) |
| river_discharge_cfs | model | 6 | 21 | 0 | 265.021 (n=21) | 0.90 (n=21) | -0.44 (n=21) |
| river_discharge_cfs | model | 7 | 21 | 0 | 275.614 (n=21) | 0.90 (n=21) | -0.43 (n=21) |
| river_discharge_cfs | persistence | 1 | 26 | 0 | 131.937 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 25 | 0 | 161.470 (n=25) | 0.84 (n=25) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 24 | 0 | 162.427 (n=24) | 0.88 (n=24) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 23 | 0 | 174.670 (n=23) | 0.87 (n=23) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 22 | 0 | 184.874 (n=22) | 0.86 (n=22) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 21 | 0 | 184.451 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 21 | 0 | 193.294 (n=21) | 0.90 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 26 | 0 | 173.872 (n=26) | 0.85 (n=26) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 25 | 0 | 197.671 (n=25) | 0.76 (n=25) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 24 | 0 | 202.174 (n=24) | 0.75 (n=24) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 23 | 0 | 190.418 (n=23) | 0.78 (n=23) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 22 | 0 | 188.189 (n=22) | 0.77 (n=22) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 21 | 0 | 184.451 (n=21) | 0.81 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 21 | 0 | 234.381 (n=21) | 1.00 (n=21) | - (n=0) |
<!-- results:end -->
