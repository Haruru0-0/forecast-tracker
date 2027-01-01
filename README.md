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
| weather_tmax | model | 1 | 53 | 0 | 3.964 (n=53) | 0.58 (n=53) | 0.17 (n=53) |
| weather_tmax | model | 2 | 53 | 0 | 4.395 (n=53) | 0.57 (n=53) | 0.07 (n=53) |
| weather_tmax | model | 3 | 52 | 0 | 4.733 (n=52) | 0.46 (n=52) | 0.07 (n=52) |
| weather_tmax | model | 4 | 51 | 0 | 4.674 (n=51) | 0.53 (n=51) | 0.11 (n=51) |
| weather_tmax | model | 5 | 50 | 0 | 4.602 (n=50) | 0.48 (n=50) | 0.12 (n=50) |
| weather_tmax | model | 6 | 49 | 0 | 4.982 (n=49) | 0.43 (n=49) | 0.00 (n=49) |
| weather_tmax | model | 7 | 48 | 0 | 4.960 (n=48) | 0.50 (n=48) | -0.02 (n=48) |
| weather_tmax | persistence | 1 | 53 | 0 | 4.840 (n=53) | 0.36 (n=53) | - (n=0) |
| weather_tmax | persistence | 2 | 53 | 0 | 5.243 (n=53) | 0.38 (n=53) | - (n=0) |
| weather_tmax | persistence | 3 | 52 | 0 | 5.492 (n=52) | 0.46 (n=52) | - (n=0) |
| weather_tmax | persistence | 4 | 51 | 0 | 5.553 (n=51) | 0.53 (n=51) | - (n=0) |
| weather_tmax | persistence | 5 | 50 | 0 | 5.442 (n=50) | 0.46 (n=50) | - (n=0) |
| weather_tmax | persistence | 6 | 49 | 0 | 4.982 (n=49) | 0.59 (n=49) | - (n=0) |
| weather_tmax | persistence | 7 | 48 | 0 | 4.885 (n=48) | 0.62 (n=48) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 53 | 0 | 4.775 (n=53) | 0.68 (n=53) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 53 | 0 | 4.723 (n=53) | 0.68 (n=53) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 52 | 0 | 5.092 (n=52) | 0.62 (n=52) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 51 | 0 | 5.278 (n=51) | 0.61 (n=51) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 50 | 0 | 5.224 (n=50) | 0.60 (n=50) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 49 | 0 | 5.498 (n=49) | 0.53 (n=49) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 48 | 0 | 4.971 (n=48) | 0.56 (n=48) | - (n=0) |
| air_quality_aqi | model | 1 | 56 | 0 | 14.562 (n=56) | 0.73 (n=56) | 0.24 (n=56) |
| air_quality_aqi | model | 2 | 55 | 0 | 15.016 (n=55) | 0.67 (n=55) | 0.25 (n=55) |
| air_quality_aqi | model | 3 | 54 | 0 | 15.975 (n=54) | 0.69 (n=54) | 0.21 (n=54) |
| air_quality_aqi | model | 4 | 53 | 0 | 14.917 (n=53) | 0.68 (n=53) | 0.24 (n=53) |
| air_quality_aqi | model | 5 | 52 | 0 | 12.518 (n=52) | 0.77 (n=52) | 0.37 (n=52) |
| air_quality_aqi | model | 6 | 51 | 0 | 12.958 (n=51) | 0.80 (n=51) | 0.31 (n=51) |
| air_quality_aqi | model | 7 | 50 | 0 | 14.145 (n=50) | 0.74 (n=50) | 0.23 (n=50) |
| air_quality_aqi | persistence | 1 | 56 | 0 | 19.632 (n=56) | 0.59 (n=56) | - (n=0) |
| air_quality_aqi | persistence | 2 | 55 | 0 | 21.339 (n=55) | 0.62 (n=55) | - (n=0) |
| air_quality_aqi | persistence | 3 | 54 | 0 | 20.755 (n=54) | 0.65 (n=54) | - (n=0) |
| air_quality_aqi | persistence | 4 | 53 | 0 | 20.070 (n=53) | 0.70 (n=53) | - (n=0) |
| air_quality_aqi | persistence | 5 | 52 | 0 | 20.679 (n=52) | 0.67 (n=52) | - (n=0) |
| air_quality_aqi | persistence | 6 | 51 | 0 | 19.040 (n=51) | 0.73 (n=51) | - (n=0) |
| air_quality_aqi | persistence | 7 | 50 | 0 | 18.474 (n=50) | 0.72 (n=50) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 56 | 0 | 19.213 (n=56) | 0.73 (n=56) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 55 | 0 | 19.924 (n=55) | 0.71 (n=55) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 54 | 0 | 20.296 (n=54) | 0.70 (n=54) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 53 | 0 | 19.657 (n=53) | 0.70 (n=53) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 52 | 0 | 19.972 (n=52) | 0.71 (n=52) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 51 | 0 | 18.912 (n=51) | 0.71 (n=51) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 50 | 0 | 19.213 (n=50) | 0.56 (n=50) | - (n=0) |
| electricity_peak_mw | model | 1 | 53 | 0 | 2811.980 (n=53) | 0.85 (n=53) | 0.20 (n=53) |
| electricity_peak_mw | model | 2 | 52 | 0 | 2670.399 (n=52) | 0.85 (n=52) | 0.31 (n=52) |
| electricity_peak_mw | model | 3 | 51 | 0 | 3052.291 (n=51) | 0.84 (n=51) | 0.20 (n=51) |
| electricity_peak_mw | model | 4 | 50 | 0 | 2638.265 (n=50) | 0.86 (n=50) | 0.29 (n=50) |
| electricity_peak_mw | model | 5 | 49 | 0 | 2906.955 (n=49) | 0.82 (n=49) | 0.17 (n=49) |
| electricity_peak_mw | model | 6 | 48 | 0 | 3027.809 (n=48) | 0.90 (n=48) | 0.16 (n=48) |
| electricity_peak_mw | model | 7 | 47 | 0 | 3294.038 (n=47) | 0.83 (n=47) | 0.12 (n=47) |
| electricity_peak_mw | persistence | 1 | 53 | 0 | 3525.472 (n=53) | 0.72 (n=53) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 52 | 0 | 3926.308 (n=52) | 0.73 (n=52) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 51 | 0 | 3804.431 (n=51) | 0.75 (n=51) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 50 | 0 | 3820.820 (n=50) | 0.76 (n=50) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 49 | 0 | 3507.980 (n=49) | 0.84 (n=49) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 48 | 0 | 3583.625 (n=48) | 0.90 (n=48) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 47 | 0 | 3837.170 (n=47) | 0.87 (n=47) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 53 | 0 | 3838.453 (n=53) | 0.89 (n=53) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 52 | 0 | 3881.808 (n=52) | 0.90 (n=52) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 51 | 0 | 3946.314 (n=51) | 0.86 (n=51) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 50 | 0 | 3707.700 (n=50) | 0.88 (n=50) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 49 | 0 | 3944.816 (n=49) | 0.86 (n=49) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 48 | 0 | 3586.104 (n=48) | 0.88 (n=48) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 47 | 0 | 3736.043 (n=47) | 0.87 (n=47) | - (n=0) |
| river_discharge_cfs | model | 1 | 45 | 1 | 212.288 (n=45) | 0.78 (n=45) | -0.26 (n=45) |
| river_discharge_cfs | model | 2 | 45 | 0 | 249.442 (n=45) | 0.69 (n=45) | -0.10 (n=45) |
| river_discharge_cfs | model | 3 | 43 | 1 | 284.896 (n=43) | 0.67 (n=43) | -0.07 (n=43) |
| river_discharge_cfs | model | 4 | 41 | 2 | 302.389 (n=41) | 0.68 (n=41) | -0.10 (n=41) |
| river_discharge_cfs | model | 5 | 40 | 2 | 329.573 (n=40) | 0.68 (n=40) | -0.15 (n=40) |
| river_discharge_cfs | model | 6 | 40 | 1 | 354.318 (n=40) | 0.62 (n=40) | -0.30 (n=40) |
| river_discharge_cfs | model | 7 | 39 | 1 | 315.482 (n=39) | 0.69 (n=39) | -0.26 (n=39) |
| river_discharge_cfs | persistence | 1 | 45 | 1 | 168.442 (n=45) | 0.69 (n=45) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 45 | 0 | 227.349 (n=45) | 0.64 (n=45) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 43 | 1 | 266.576 (n=43) | 0.63 (n=43) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 41 | 2 | 279.360 (n=41) | 0.61 (n=41) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 40 | 2 | 286.001 (n=40) | 0.57 (n=40) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 40 | 1 | 272.763 (n=40) | 0.70 (n=40) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 39 | 1 | 249.457 (n=39) | 0.74 (n=39) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 45 | 1 | 258.074 (n=45) | 0.76 (n=45) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 45 | 0 | 265.295 (n=45) | 0.69 (n=45) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 43 | 1 | 280.449 (n=43) | 0.65 (n=43) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 41 | 2 | 275.034 (n=41) | 0.66 (n=41) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 40 | 2 | 286.624 (n=40) | 0.65 (n=40) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 40 | 1 | 296.453 (n=40) | 0.68 (n=40) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 39 | 1 | 256.616 (n=39) | 0.92 (n=39) | - (n=0) |
<!-- results:end -->
