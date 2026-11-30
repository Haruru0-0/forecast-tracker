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
| weather_tmax | model | 1 | 24 | 0 | 3.841 (n=24) | 0.54 (n=24) | 0.06 (n=24) |
| weather_tmax | model | 2 | 23 | 0 | 4.709 (n=23) | 0.43 (n=23) | -0.18 (n=23) |
| weather_tmax | model | 3 | 22 | 0 | 4.805 (n=22) | 0.32 (n=22) | -0.06 (n=22) |
| weather_tmax | model | 4 | 21 | 0 | 4.672 (n=21) | 0.48 (n=21) | -0.03 (n=21) |
| weather_tmax | model | 5 | 20 | 0 | 4.214 (n=20) | 0.40 (n=20) | 0.00 (n=20) |
| weather_tmax | model | 6 | 19 | 0 | 4.602 (n=19) | 0.32 (n=19) | -0.25 (n=19) |
| weather_tmax | model | 7 | 18 | 0 | 4.736 (n=18) | 0.39 (n=18) | -0.45 (n=18) |
| weather_tmax | persistence | 1 | 24 | 0 | 4.483 (n=24) | 0.29 (n=24) | - (n=0) |
| weather_tmax | persistence | 2 | 23 | 0 | 5.191 (n=23) | 0.26 (n=23) | - (n=0) |
| weather_tmax | persistence | 3 | 22 | 0 | 5.745 (n=22) | 0.36 (n=22) | - (n=0) |
| weather_tmax | persistence | 4 | 21 | 0 | 5.357 (n=21) | 0.43 (n=21) | - (n=0) |
| weather_tmax | persistence | 5 | 20 | 0 | 4.225 (n=20) | 0.65 (n=20) | - (n=0) |
| weather_tmax | persistence | 6 | 19 | 0 | 3.684 (n=19) | 0.74 (n=19) | - (n=0) |
| weather_tmax | persistence | 7 | 18 | 0 | 3.272 (n=18) | 0.78 (n=18) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 24 | 0 | 4.088 (n=24) | 0.75 (n=24) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 23 | 0 | 4.000 (n=23) | 0.74 (n=23) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 22 | 0 | 4.532 (n=22) | 0.64 (n=22) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 21 | 0 | 4.529 (n=21) | 0.62 (n=21) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 20 | 0 | 4.585 (n=20) | 0.65 (n=20) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 19 | 0 | 3.684 (n=19) | 0.74 (n=19) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 18 | 0 | 5.978 (n=18) | 0.50 (n=18) | - (n=0) |
| air_quality_aqi | model | 1 | 26 | 0 | 13.757 (n=26) | 0.73 (n=26) | 0.25 (n=26) |
| air_quality_aqi | model | 2 | 25 | 0 | 14.474 (n=25) | 0.60 (n=25) | 0.32 (n=25) |
| air_quality_aqi | model | 3 | 24 | 0 | 15.217 (n=24) | 0.62 (n=24) | 0.30 (n=24) |
| air_quality_aqi | model | 4 | 23 | 0 | 14.241 (n=23) | 0.57 (n=23) | 0.28 (n=23) |
| air_quality_aqi | model | 5 | 22 | 0 | 11.952 (n=22) | 0.68 (n=22) | 0.44 (n=22) |
| air_quality_aqi | model | 6 | 21 | 0 | 10.614 (n=21) | 0.71 (n=21) | 0.48 (n=21) |
| air_quality_aqi | model | 7 | 20 | 0 | 13.153 (n=20) | 0.65 (n=20) | 0.26 (n=20) |
| air_quality_aqi | persistence | 1 | 26 | 0 | 18.312 (n=26) | 0.54 (n=26) | - (n=0) |
| air_quality_aqi | persistence | 2 | 25 | 0 | 21.279 (n=25) | 0.56 (n=25) | - (n=0) |
| air_quality_aqi | persistence | 3 | 24 | 0 | 21.848 (n=24) | 0.54 (n=24) | - (n=0) |
| air_quality_aqi | persistence | 4 | 23 | 0 | 19.735 (n=23) | 0.65 (n=23) | - (n=0) |
| air_quality_aqi | persistence | 5 | 22 | 0 | 21.340 (n=22) | 0.55 (n=22) | - (n=0) |
| air_quality_aqi | persistence | 6 | 21 | 0 | 20.545 (n=21) | 0.62 (n=21) | - (n=0) |
| air_quality_aqi | persistence | 7 | 20 | 0 | 20.724 (n=20) | 0.60 (n=20) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 26 | 0 | 20.821 (n=26) | 0.62 (n=26) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 25 | 0 | 21.617 (n=25) | 0.60 (n=25) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 24 | 0 | 22.249 (n=24) | 0.58 (n=24) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 23 | 0 | 21.671 (n=23) | 0.57 (n=23) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 22 | 0 | 21.382 (n=22) | 0.59 (n=22) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 21 | 0 | 20.545 (n=21) | 0.62 (n=21) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 20 | 0 | 17.670 (n=20) | 0.60 (n=20) | - (n=0) |
| electricity_peak_mw | model | 1 | 24 | 0 | 2396.234 (n=24) | 0.83 (n=24) | 0.08 (n=24) |
| electricity_peak_mw | model | 2 | 23 | 0 | 2273.533 (n=23) | 0.78 (n=23) | 0.23 (n=23) |
| electricity_peak_mw | model | 3 | 23 | 0 | 2613.749 (n=23) | 0.87 (n=23) | 0.24 (n=23) |
| electricity_peak_mw | model | 4 | 22 | 0 | 2267.763 (n=22) | 0.91 (n=22) | 0.36 (n=22) |
| electricity_peak_mw | model | 5 | 21 | 0 | 2444.038 (n=21) | 0.86 (n=21) | 0.32 (n=21) |
| electricity_peak_mw | model | 6 | 20 | 0 | 2957.662 (n=20) | 0.90 (n=20) | 0.19 (n=20) |
| electricity_peak_mw | model | 7 | 19 | 0 | 3626.441 (n=19) | 0.79 (n=19) | 0.04 (n=19) |
| electricity_peak_mw | persistence | 1 | 24 | 0 | 2601.625 (n=24) | 0.79 (n=24) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 23 | 0 | 2967.783 (n=23) | 0.87 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 23 | 0 | 3446.174 (n=23) | 0.78 (n=23) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 22 | 0 | 3563.455 (n=22) | 0.77 (n=22) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 21 | 0 | 3578.095 (n=21) | 0.86 (n=21) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 20 | 0 | 3666.250 (n=20) | 0.95 (n=20) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 19 | 0 | 3774.053 (n=19) | 1.00 (n=19) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 24 | 0 | 3484.083 (n=24) | 0.96 (n=24) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 23 | 0 | 3706.826 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 23 | 0 | 3550.478 (n=23) | 0.96 (n=23) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 22 | 0 | 3551.727 (n=22) | 0.95 (n=22) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 21 | 0 | 3683.238 (n=21) | 0.95 (n=21) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 20 | 0 | 3666.250 (n=20) | 0.95 (n=20) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 19 | 0 | 4902.789 (n=19) | 1.00 (n=19) | - (n=0) |
| river_discharge_cfs | model | 1 | 23 | 0 | 181.337 (n=23) | 0.83 (n=23) | -0.22 (n=23) |
| river_discharge_cfs | model | 2 | 22 | 0 | 224.258 (n=22) | 0.68 (n=22) | -0.23 (n=22) |
| river_discharge_cfs | model | 3 | 21 | 0 | 258.978 (n=21) | 0.81 (n=21) | -0.40 (n=21) |
| river_discharge_cfs | model | 4 | 21 | 0 | 254.407 (n=21) | 0.81 (n=21) | -0.33 (n=21) |
| river_discharge_cfs | model | 5 | 20 | 0 | 268.731 (n=20) | 0.90 (n=20) | -0.33 (n=20) |
| river_discharge_cfs | model | 6 | 19 | 0 | 271.149 (n=19) | 0.89 (n=19) | -0.36 (n=19) |
| river_discharge_cfs | model | 7 | 18 | 0 | 297.250 (n=18) | 0.89 (n=18) | -0.77 (n=18) |
| river_discharge_cfs | persistence | 1 | 23 | 0 | 148.143 (n=23) | 0.83 (n=23) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 22 | 0 | 181.969 (n=22) | 0.82 (n=22) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 21 | 0 | 184.465 (n=21) | 0.86 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 21 | 0 | 190.586 (n=21) | 0.86 (n=21) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 20 | 0 | 202.138 (n=20) | 0.85 (n=20) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 19 | 0 | 199.852 (n=19) | 0.79 (n=19) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 18 | 0 | 216.537 (n=18) | 0.89 (n=18) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 23 | 0 | 192.846 (n=23) | 0.83 (n=23) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 22 | 0 | 220.752 (n=22) | 0.73 (n=22) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 21 | 0 | 226.998 (n=21) | 0.71 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 21 | 0 | 206.737 (n=21) | 0.76 (n=21) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 20 | 0 | 204.207 (n=20) | 0.75 (n=20) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 19 | 0 | 199.852 (n=19) | 0.79 (n=19) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 18 | 0 | 168.192 (n=18) | 1.00 (n=18) | - (n=0) |
<!-- results:end -->
