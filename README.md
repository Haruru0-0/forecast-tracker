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
| weather_tmax | model | 1 | 43 | 0 | 3.579 (n=43) | 0.60 (n=43) | 0.21 (n=43) |
| weather_tmax | model | 2 | 42 | 0 | 4.262 (n=42) | 0.55 (n=42) | 0.04 (n=42) |
| weather_tmax | model | 3 | 41 | 0 | 4.410 (n=41) | 0.44 (n=41) | 0.10 (n=41) |
| weather_tmax | model | 4 | 40 | 0 | 4.634 (n=40) | 0.50 (n=40) | 0.09 (n=40) |
| weather_tmax | model | 5 | 39 | 0 | 4.262 (n=39) | 0.49 (n=39) | 0.16 (n=39) |
| weather_tmax | model | 6 | 38 | 0 | 4.689 (n=38) | 0.37 (n=38) | 0.01 (n=38) |
| weather_tmax | model | 7 | 37 | 0 | 4.457 (n=37) | 0.51 (n=37) | 0.09 (n=37) |
| weather_tmax | persistence | 1 | 43 | 0 | 4.616 (n=43) | 0.33 (n=43) | - (n=0) |
| weather_tmax | persistence | 2 | 42 | 0 | 5.326 (n=42) | 0.36 (n=42) | - (n=0) |
| weather_tmax | persistence | 3 | 41 | 0 | 5.763 (n=41) | 0.44 (n=41) | - (n=0) |
| weather_tmax | persistence | 4 | 40 | 0 | 5.708 (n=40) | 0.42 (n=40) | - (n=0) |
| weather_tmax | persistence | 5 | 39 | 0 | 5.223 (n=39) | 0.49 (n=39) | - (n=0) |
| weather_tmax | persistence | 6 | 38 | 0 | 4.716 (n=38) | 0.61 (n=38) | - (n=0) |
| weather_tmax | persistence | 7 | 37 | 0 | 4.919 (n=37) | 0.62 (n=37) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 43 | 0 | 4.512 (n=43) | 0.72 (n=43) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 42 | 0 | 4.429 (n=42) | 0.71 (n=42) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 41 | 0 | 4.890 (n=41) | 0.63 (n=41) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 40 | 0 | 5.120 (n=40) | 0.60 (n=40) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 39 | 0 | 5.054 (n=39) | 0.59 (n=39) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 38 | 0 | 5.432 (n=38) | 0.55 (n=38) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 37 | 0 | 4.886 (n=37) | 0.59 (n=37) | - (n=0) |
| air_quality_aqi | model | 1 | 45 | 0 | 14.478 (n=45) | 0.71 (n=45) | 0.23 (n=45) |
| air_quality_aqi | model | 2 | 44 | 0 | 14.931 (n=44) | 0.66 (n=44) | 0.24 (n=44) |
| air_quality_aqi | model | 3 | 43 | 0 | 15.775 (n=43) | 0.70 (n=43) | 0.22 (n=43) |
| air_quality_aqi | model | 4 | 42 | 0 | 14.838 (n=42) | 0.67 (n=42) | 0.23 (n=42) |
| air_quality_aqi | model | 5 | 41 | 0 | 13.236 (n=41) | 0.73 (n=41) | 0.33 (n=41) |
| air_quality_aqi | model | 6 | 40 | 0 | 12.983 (n=40) | 0.78 (n=40) | 0.28 (n=40) |
| air_quality_aqi | model | 7 | 39 | 0 | 14.422 (n=39) | 0.72 (n=39) | 0.19 (n=39) |
| air_quality_aqi | persistence | 1 | 45 | 0 | 19.201 (n=45) | 0.60 (n=45) | - (n=0) |
| air_quality_aqi | persistence | 2 | 44 | 0 | 21.011 (n=44) | 0.61 (n=44) | - (n=0) |
| air_quality_aqi | persistence | 3 | 43 | 0 | 21.542 (n=43) | 0.60 (n=43) | - (n=0) |
| air_quality_aqi | persistence | 4 | 42 | 0 | 20.731 (n=42) | 0.69 (n=42) | - (n=0) |
| air_quality_aqi | persistence | 5 | 41 | 0 | 20.565 (n=41) | 0.63 (n=41) | - (n=0) |
| air_quality_aqi | persistence | 6 | 40 | 0 | 18.379 (n=40) | 0.70 (n=40) | - (n=0) |
| air_quality_aqi | persistence | 7 | 39 | 0 | 17.900 (n=39) | 0.67 (n=39) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 45 | 0 | 18.788 (n=45) | 0.71 (n=45) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 44 | 0 | 19.667 (n=44) | 0.68 (n=44) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 43 | 0 | 20.128 (n=43) | 0.67 (n=43) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 42 | 0 | 19.318 (n=42) | 0.67 (n=42) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 41 | 0 | 19.709 (n=41) | 0.68 (n=41) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 40 | 0 | 18.006 (n=40) | 0.70 (n=40) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 39 | 0 | 18.769 (n=39) | 0.59 (n=39) | - (n=0) |
| electricity_peak_mw | model | 1 | 42 | 0 | 2475.348 (n=42) | 0.83 (n=42) | 0.09 (n=42) |
| electricity_peak_mw | model | 2 | 41 | 0 | 2390.177 (n=41) | 0.88 (n=41) | 0.24 (n=41) |
| electricity_peak_mw | model | 3 | 40 | 0 | 2939.960 (n=40) | 0.85 (n=40) | 0.11 (n=40) |
| electricity_peak_mw | model | 4 | 39 | 0 | 2480.095 (n=39) | 0.87 (n=39) | 0.26 (n=39) |
| electricity_peak_mw | model | 5 | 38 | 0 | 2598.645 (n=38) | 0.84 (n=38) | 0.20 (n=38) |
| electricity_peak_mw | model | 6 | 37 | 0 | 2896.354 (n=37) | 0.92 (n=37) | 0.15 (n=37) |
| electricity_peak_mw | model | 7 | 36 | 0 | 3257.791 (n=36) | 0.83 (n=36) | 0.06 (n=36) |
| electricity_peak_mw | persistence | 1 | 42 | 0 | 2721.857 (n=42) | 0.81 (n=42) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 41 | 0 | 3155.878 (n=41) | 0.85 (n=41) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 40 | 0 | 3309.025 (n=40) | 0.80 (n=40) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 39 | 0 | 3633.744 (n=39) | 0.74 (n=39) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 38 | 0 | 3267.132 (n=38) | 0.82 (n=38) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 37 | 0 | 3404.892 (n=37) | 0.92 (n=37) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 36 | 0 | 3468.694 (n=36) | 0.89 (n=36) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 42 | 0 | 3555.619 (n=42) | 0.90 (n=42) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 41 | 0 | 3603.707 (n=41) | 0.93 (n=41) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 40 | 0 | 3679.000 (n=40) | 0.88 (n=40) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 39 | 0 | 3366.231 (n=39) | 0.90 (n=39) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 38 | 0 | 3663.000 (n=38) | 0.87 (n=38) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 37 | 0 | 3436.378 (n=37) | 0.89 (n=37) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 36 | 0 | 3935.972 (n=36) | 0.89 (n=36) | - (n=0) |
| river_discharge_cfs | model | 1 | 34 | 1 | 193.191 (n=34) | 0.79 (n=34) | -0.48 (n=34) |
| river_discharge_cfs | model | 2 | 35 | 0 | 245.151 (n=35) | 0.66 (n=35) | -0.45 (n=35) |
| river_discharge_cfs | model | 3 | 33 | 1 | 269.112 (n=33) | 0.70 (n=33) | -0.44 (n=33) |
| river_discharge_cfs | model | 4 | 31 | 2 | 297.724 (n=31) | 0.68 (n=31) | -0.48 (n=31) |
| river_discharge_cfs | model | 5 | 31 | 2 | 325.378 (n=31) | 0.68 (n=31) | -0.52 (n=31) |
| river_discharge_cfs | model | 6 | 32 | 1 | 342.808 (n=32) | 0.66 (n=32) | -0.59 (n=32) |
| river_discharge_cfs | model | 7 | 32 | 1 | 317.442 (n=32) | 0.69 (n=32) | -0.50 (n=32) |
| river_discharge_cfs | persistence | 1 | 34 | 1 | 130.158 (n=34) | 0.79 (n=34) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 35 | 0 | 169.283 (n=35) | 0.74 (n=35) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 33 | 1 | 186.714 (n=33) | 0.73 (n=33) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 31 | 2 | 200.603 (n=31) | 0.71 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 31 | 2 | 213.764 (n=31) | 0.68 (n=31) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 32 | 1 | 215.033 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 32 | 1 | 211.539 (n=32) | 0.81 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 34 | 1 | 178.389 (n=34) | 0.88 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 35 | 0 | 184.839 (n=35) | 0.80 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 33 | 1 | 198.459 (n=33) | 0.76 (n=33) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 31 | 2 | 206.618 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 31 | 2 | 215.089 (n=31) | 0.74 (n=31) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 32 | 1 | 226.942 (n=32) | 0.78 (n=32) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 32 | 1 | 226.302 (n=32) | 1.00 (n=32) | - (n=0) |
<!-- results:end -->
