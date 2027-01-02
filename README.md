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
| weather_tmax | model | 1 | 54 | 0 | 3.921 (n=54) | 0.59 (n=54) | 0.20 (n=54) |
| weather_tmax | model | 2 | 53 | 0 | 4.395 (n=53) | 0.57 (n=53) | 0.07 (n=53) |
| weather_tmax | model | 3 | 53 | 0 | 4.661 (n=53) | 0.47 (n=53) | 0.11 (n=53) |
| weather_tmax | model | 4 | 52 | 0 | 4.604 (n=52) | 0.54 (n=52) | 0.15 (n=52) |
| weather_tmax | model | 5 | 51 | 0 | 4.541 (n=51) | 0.49 (n=51) | 0.15 (n=51) |
| weather_tmax | model | 6 | 50 | 0 | 4.925 (n=50) | 0.44 (n=50) | 0.04 (n=50) |
| weather_tmax | model | 7 | 49 | 0 | 4.873 (n=49) | 0.51 (n=49) | -0.01 (n=49) |
| weather_tmax | persistence | 1 | 54 | 0 | 4.889 (n=54) | 0.35 (n=54) | - (n=0) |
| weather_tmax | persistence | 2 | 53 | 0 | 5.243 (n=53) | 0.38 (n=53) | - (n=0) |
| weather_tmax | persistence | 3 | 53 | 0 | 5.498 (n=53) | 0.45 (n=53) | - (n=0) |
| weather_tmax | persistence | 4 | 52 | 0 | 5.469 (n=52) | 0.54 (n=52) | - (n=0) |
| weather_tmax | persistence | 5 | 51 | 0 | 5.475 (n=51) | 0.45 (n=51) | - (n=0) |
| weather_tmax | persistence | 6 | 50 | 0 | 5.138 (n=50) | 0.58 (n=50) | - (n=0) |
| weather_tmax | persistence | 7 | 49 | 0 | 4.802 (n=49) | 0.63 (n=49) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 54 | 0 | 4.915 (n=54) | 0.67 (n=54) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 53 | 0 | 4.723 (n=53) | 0.68 (n=53) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 53 | 0 | 5.228 (n=53) | 0.60 (n=53) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 52 | 0 | 5.413 (n=52) | 0.60 (n=52) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 51 | 0 | 5.363 (n=51) | 0.59 (n=51) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 50 | 0 | 5.644 (n=50) | 0.52 (n=50) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 49 | 0 | 4.982 (n=49) | 0.55 (n=49) | - (n=0) |
| air_quality_aqi | model | 1 | 57 | 0 | 14.404 (n=57) | 0.74 (n=57) | 0.25 (n=57) |
| air_quality_aqi | model | 2 | 56 | 0 | 14.924 (n=56) | 0.68 (n=56) | 0.25 (n=56) |
| air_quality_aqi | model | 3 | 55 | 0 | 15.937 (n=55) | 0.69 (n=55) | 0.21 (n=55) |
| air_quality_aqi | model | 4 | 54 | 0 | 14.891 (n=54) | 0.69 (n=54) | 0.24 (n=54) |
| air_quality_aqi | model | 5 | 53 | 0 | 12.400 (n=53) | 0.77 (n=53) | 0.38 (n=53) |
| air_quality_aqi | model | 6 | 52 | 0 | 12.937 (n=52) | 0.81 (n=52) | 0.31 (n=52) |
| air_quality_aqi | model | 7 | 51 | 0 | 14.077 (n=51) | 0.75 (n=51) | 0.23 (n=51) |
| air_quality_aqi | persistence | 1 | 57 | 0 | 19.572 (n=57) | 0.60 (n=57) | - (n=0) |
| air_quality_aqi | persistence | 2 | 56 | 0 | 21.009 (n=56) | 0.62 (n=56) | - (n=0) |
| air_quality_aqi | persistence | 3 | 55 | 0 | 20.581 (n=55) | 0.65 (n=55) | - (n=0) |
| air_quality_aqi | persistence | 4 | 54 | 0 | 19.705 (n=54) | 0.70 (n=54) | - (n=0) |
| air_quality_aqi | persistence | 5 | 53 | 0 | 20.631 (n=53) | 0.68 (n=53) | - (n=0) |
| air_quality_aqi | persistence | 6 | 52 | 0 | 18.940 (n=52) | 0.73 (n=52) | - (n=0) |
| air_quality_aqi | persistence | 7 | 51 | 0 | 18.382 (n=51) | 0.73 (n=51) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 57 | 0 | 19.120 (n=57) | 0.74 (n=57) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 56 | 0 | 19.816 (n=56) | 0.71 (n=56) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 55 | 0 | 20.179 (n=55) | 0.71 (n=55) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 54 | 0 | 19.550 (n=54) | 0.70 (n=54) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 53 | 0 | 19.857 (n=53) | 0.72 (n=53) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 52 | 0 | 18.815 (n=52) | 0.71 (n=52) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 51 | 0 | 18.973 (n=51) | 0.57 (n=51) | - (n=0) |
| electricity_peak_mw | model | 1 | 54 | 0 | 2823.144 (n=54) | 0.85 (n=54) | 0.22 (n=54) |
| electricity_peak_mw | model | 2 | 53 | 0 | 2748.027 (n=53) | 0.83 (n=53) | 0.31 (n=53) |
| electricity_peak_mw | model | 3 | 52 | 0 | 3145.130 (n=52) | 0.83 (n=52) | 0.16 (n=52) |
| electricity_peak_mw | model | 4 | 51 | 0 | 2685.279 (n=51) | 0.86 (n=51) | 0.28 (n=51) |
| electricity_peak_mw | model | 5 | 50 | 0 | 2881.836 (n=50) | 0.82 (n=50) | 0.21 (n=50) |
| electricity_peak_mw | model | 6 | 49 | 0 | 3039.073 (n=49) | 0.90 (n=49) | 0.18 (n=49) |
| electricity_peak_mw | model | 7 | 48 | 0 | 3285.800 (n=48) | 0.83 (n=48) | 0.13 (n=48) |
| electricity_peak_mw | persistence | 1 | 54 | 0 | 3609.833 (n=54) | 0.70 (n=54) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 53 | 0 | 4018.132 (n=53) | 0.72 (n=53) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 52 | 0 | 3740.692 (n=52) | 0.75 (n=52) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 51 | 0 | 3753.431 (n=51) | 0.76 (n=51) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 50 | 0 | 3628.880 (n=50) | 0.84 (n=50) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 49 | 0 | 3714.918 (n=49) | 0.90 (n=49) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 48 | 0 | 3891.667 (n=48) | 0.88 (n=48) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 54 | 0 | 3952.870 (n=54) | 0.89 (n=54) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 53 | 0 | 3997.566 (n=53) | 0.91 (n=53) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 52 | 0 | 4063.058 (n=52) | 0.87 (n=52) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 51 | 0 | 3831.412 (n=51) | 0.88 (n=51) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 50 | 0 | 4066.260 (n=50) | 0.86 (n=50) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 49 | 0 | 3717.347 (n=49) | 0.88 (n=49) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 48 | 0 | 3767.500 (n=48) | 0.88 (n=48) | - (n=0) |
| river_discharge_cfs | model | 1 | 46 | 1 | 216.046 (n=46) | 0.76 (n=46) | -0.30 (n=46) |
| river_discharge_cfs | model | 2 | 46 | 0 | 255.364 (n=46) | 0.67 (n=46) | -0.13 (n=46) |
| river_discharge_cfs | model | 3 | 44 | 1 | 287.149 (n=44) | 0.66 (n=44) | -0.06 (n=44) |
| river_discharge_cfs | model | 4 | 42 | 2 | 310.077 (n=42) | 0.67 (n=42) | -0.08 (n=42) |
| river_discharge_cfs | model | 5 | 41 | 2 | 334.164 (n=41) | 0.66 (n=41) | -0.12 (n=41) |
| river_discharge_cfs | model | 6 | 41 | 1 | 363.189 (n=41) | 0.61 (n=41) | -0.27 (n=41) |
| river_discharge_cfs | model | 7 | 40 | 1 | 314.634 (n=40) | 0.70 (n=40) | -0.26 (n=40) |
| river_discharge_cfs | persistence | 1 | 46 | 1 | 165.804 (n=46) | 0.70 (n=46) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 46 | 0 | 225.644 (n=46) | 0.65 (n=46) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 44 | 1 | 270.378 (n=44) | 0.61 (n=44) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 42 | 2 | 288.026 (n=42) | 0.60 (n=42) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 41 | 2 | 297.837 (n=41) | 0.56 (n=41) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 41 | 1 | 286.909 (n=41) | 0.68 (n=41) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 40 | 1 | 260.766 (n=40) | 0.72 (n=40) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 46 | 1 | 271.002 (n=46) | 0.74 (n=46) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 46 | 0 | 278.067 (n=46) | 0.67 (n=46) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 44 | 1 | 293.456 (n=44) | 0.64 (n=44) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 42 | 2 | 288.790 (n=42) | 0.64 (n=42) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 41 | 2 | 300.432 (n=41) | 0.63 (n=41) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 41 | 1 | 310.022 (n=41) | 0.66 (n=41) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 40 | 1 | 250.645 (n=40) | 0.93 (n=40) | - (n=0) |
<!-- results:end -->
