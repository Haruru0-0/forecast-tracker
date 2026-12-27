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
| weather_tmax | model | 1 | 49 | 0 | 3.956 (n=49) | 0.57 (n=49) | 0.17 (n=49) |
| weather_tmax | model | 2 | 48 | 0 | 4.566 (n=48) | 0.52 (n=48) | 0.03 (n=48) |
| weather_tmax | model | 3 | 47 | 0 | 4.655 (n=47) | 0.43 (n=47) | 0.09 (n=47) |
| weather_tmax | model | 4 | 46 | 0 | 4.668 (n=46) | 0.50 (n=46) | 0.12 (n=46) |
| weather_tmax | model | 5 | 45 | 0 | 4.615 (n=45) | 0.47 (n=45) | 0.12 (n=45) |
| weather_tmax | model | 6 | 44 | 0 | 5.104 (n=44) | 0.36 (n=44) | -0.01 (n=44) |
| weather_tmax | model | 7 | 43 | 0 | 5.004 (n=43) | 0.47 (n=43) | 0.02 (n=43) |
| weather_tmax | persistence | 1 | 49 | 0 | 4.818 (n=49) | 0.33 (n=49) | - (n=0) |
| weather_tmax | persistence | 2 | 48 | 0 | 5.440 (n=48) | 0.33 (n=48) | - (n=0) |
| weather_tmax | persistence | 3 | 47 | 0 | 5.698 (n=47) | 0.43 (n=47) | - (n=0) |
| weather_tmax | persistence | 4 | 46 | 0 | 5.639 (n=46) | 0.48 (n=46) | - (n=0) |
| weather_tmax | persistence | 5 | 45 | 0 | 5.338 (n=45) | 0.47 (n=45) | - (n=0) |
| weather_tmax | persistence | 6 | 44 | 0 | 5.034 (n=44) | 0.59 (n=44) | - (n=0) |
| weather_tmax | persistence | 7 | 43 | 0 | 5.081 (n=43) | 0.60 (n=43) | - (n=0) |
| weather_tmax | seasonal_naive | 1 | 49 | 0 | 4.757 (n=49) | 0.69 (n=49) | - (n=0) |
| weather_tmax | seasonal_naive | 2 | 48 | 0 | 4.690 (n=48) | 0.69 (n=48) | - (n=0) |
| weather_tmax | seasonal_naive | 3 | 47 | 0 | 5.098 (n=47) | 0.62 (n=47) | - (n=0) |
| weather_tmax | seasonal_naive | 4 | 46 | 0 | 5.304 (n=46) | 0.61 (n=46) | - (n=0) |
| weather_tmax | seasonal_naive | 5 | 45 | 0 | 5.244 (n=45) | 0.60 (n=45) | - (n=0) |
| weather_tmax | seasonal_naive | 6 | 44 | 0 | 5.609 (n=44) | 0.52 (n=44) | - (n=0) |
| weather_tmax | seasonal_naive | 7 | 43 | 0 | 5.247 (n=43) | 0.53 (n=43) | - (n=0) |
| air_quality_aqi | model | 1 | 51 | 0 | 14.771 (n=51) | 0.71 (n=51) | 0.19 (n=51) |
| air_quality_aqi | model | 2 | 50 | 0 | 15.434 (n=50) | 0.66 (n=50) | 0.19 (n=50) |
| air_quality_aqi | model | 3 | 49 | 0 | 16.245 (n=49) | 0.67 (n=49) | 0.16 (n=49) |
| air_quality_aqi | model | 4 | 48 | 0 | 15.102 (n=48) | 0.67 (n=48) | 0.19 (n=48) |
| air_quality_aqi | model | 5 | 47 | 0 | 12.810 (n=47) | 0.74 (n=47) | 0.33 (n=47) |
| air_quality_aqi | model | 6 | 46 | 0 | 12.818 (n=46) | 0.80 (n=46) | 0.28 (n=46) |
| air_quality_aqi | model | 7 | 45 | 0 | 14.306 (n=45) | 0.73 (n=45) | 0.18 (n=45) |
| air_quality_aqi | persistence | 1 | 51 | 0 | 19.782 (n=51) | 0.59 (n=51) | - (n=0) |
| air_quality_aqi | persistence | 2 | 50 | 0 | 21.878 (n=50) | 0.60 (n=50) | - (n=0) |
| air_quality_aqi | persistence | 3 | 49 | 0 | 22.085 (n=49) | 0.61 (n=49) | - (n=0) |
| air_quality_aqi | persistence | 4 | 48 | 0 | 21.168 (n=48) | 0.69 (n=48) | - (n=0) |
| air_quality_aqi | persistence | 5 | 47 | 0 | 20.979 (n=47) | 0.64 (n=47) | - (n=0) |
| air_quality_aqi | persistence | 6 | 46 | 0 | 17.954 (n=46) | 0.74 (n=46) | - (n=0) |
| air_quality_aqi | persistence | 7 | 45 | 0 | 17.407 (n=45) | 0.71 (n=45) | - (n=0) |
| air_quality_aqi | seasonal_naive | 1 | 51 | 0 | 18.251 (n=51) | 0.75 (n=51) | - (n=0) |
| air_quality_aqi | seasonal_naive | 2 | 50 | 0 | 19.014 (n=50) | 0.72 (n=50) | - (n=0) |
| air_quality_aqi | seasonal_naive | 3 | 49 | 0 | 19.405 (n=49) | 0.71 (n=49) | - (n=0) |
| air_quality_aqi | seasonal_naive | 4 | 48 | 0 | 18.681 (n=48) | 0.71 (n=48) | - (n=0) |
| air_quality_aqi | seasonal_naive | 5 | 47 | 0 | 19.008 (n=47) | 0.72 (n=47) | - (n=0) |
| air_quality_aqi | seasonal_naive | 6 | 46 | 0 | 17.813 (n=46) | 0.72 (n=46) | - (n=0) |
| air_quality_aqi | seasonal_naive | 7 | 45 | 0 | 19.822 (n=45) | 0.53 (n=45) | - (n=0) |
| electricity_peak_mw | model | 1 | 48 | 0 | 2733.606 (n=48) | 0.83 (n=48) | 0.11 (n=48) |
| electricity_peak_mw | model | 2 | 47 | 0 | 2672.529 (n=47) | 0.83 (n=47) | 0.27 (n=47) |
| electricity_peak_mw | model | 3 | 46 | 0 | 3154.161 (n=46) | 0.83 (n=46) | 0.18 (n=46) |
| electricity_peak_mw | model | 4 | 45 | 0 | 2710.110 (n=45) | 0.84 (n=45) | 0.25 (n=45) |
| electricity_peak_mw | model | 5 | 44 | 0 | 2901.228 (n=44) | 0.82 (n=44) | 0.19 (n=44) |
| electricity_peak_mw | model | 6 | 43 | 0 | 3093.903 (n=43) | 0.88 (n=43) | 0.11 (n=43) |
| electricity_peak_mw | model | 7 | 42 | 0 | 3428.055 (n=42) | 0.81 (n=42) | 0.01 (n=42) |
| electricity_peak_mw | persistence | 1 | 48 | 0 | 3079.062 (n=48) | 0.77 (n=48) | - (n=0) |
| electricity_peak_mw | persistence | 2 | 47 | 0 | 3682.957 (n=47) | 0.77 (n=47) | - (n=0) |
| electricity_peak_mw | persistence | 3 | 46 | 0 | 3867.283 (n=46) | 0.74 (n=46) | - (n=0) |
| electricity_peak_mw | persistence | 4 | 45 | 0 | 4044.533 (n=45) | 0.73 (n=45) | - (n=0) |
| electricity_peak_mw | persistence | 5 | 44 | 0 | 3570.500 (n=44) | 0.84 (n=44) | - (n=0) |
| electricity_peak_mw | persistence | 6 | 43 | 0 | 3469.302 (n=43) | 0.93 (n=43) | - (n=0) |
| electricity_peak_mw | persistence | 7 | 42 | 0 | 3458.690 (n=42) | 0.90 (n=42) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 1 | 48 | 0 | 3762.583 (n=48) | 0.92 (n=48) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 2 | 47 | 0 | 3808.936 (n=47) | 0.94 (n=47) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 3 | 46 | 0 | 3878.870 (n=46) | 0.89 (n=46) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 4 | 45 | 0 | 3612.244 (n=45) | 0.91 (n=45) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 5 | 44 | 0 | 3874.136 (n=44) | 0.89 (n=44) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 6 | 43 | 0 | 3472.070 (n=43) | 0.91 (n=43) | - (n=0) |
| electricity_peak_mw | seasonal_naive | 7 | 42 | 0 | 3892.833 (n=42) | 0.86 (n=42) | - (n=0) |
| river_discharge_cfs | model | 1 | 40 | 1 | 214.419 (n=40) | 0.78 (n=40) | -0.43 (n=40) |
| river_discharge_cfs | model | 2 | 40 | 0 | 255.826 (n=40) | 0.68 (n=40) | -0.26 (n=40) |
| river_discharge_cfs | model | 3 | 38 | 1 | 298.911 (n=38) | 0.66 (n=38) | -0.26 (n=38) |
| river_discharge_cfs | model | 4 | 36 | 2 | 321.652 (n=36) | 0.64 (n=36) | -0.33 (n=36) |
| river_discharge_cfs | model | 5 | 35 | 2 | 338.200 (n=35) | 0.63 (n=35) | -0.37 (n=35) |
| river_discharge_cfs | model | 6 | 35 | 1 | 350.698 (n=35) | 0.63 (n=35) | -0.46 (n=35) |
| river_discharge_cfs | model | 7 | 34 | 1 | 318.825 (n=34) | 0.68 (n=34) | -0.42 (n=34) |
| river_discharge_cfs | persistence | 1 | 40 | 1 | 150.360 (n=40) | 0.75 (n=40) | - (n=0) |
| river_discharge_cfs | persistence | 2 | 40 | 0 | 202.808 (n=40) | 0.70 (n=40) | - (n=0) |
| river_discharge_cfs | persistence | 3 | 38 | 1 | 237.654 (n=38) | 0.66 (n=38) | - (n=0) |
| river_discharge_cfs | persistence | 4 | 36 | 2 | 240.950 (n=36) | 0.67 (n=36) | - (n=0) |
| river_discharge_cfs | persistence | 5 | 35 | 2 | 247.642 (n=35) | 0.63 (n=35) | - (n=0) |
| river_discharge_cfs | persistence | 6 | 35 | 1 | 240.239 (n=35) | 0.74 (n=35) | - (n=0) |
| river_discharge_cfs | persistence | 7 | 34 | 1 | 225.196 (n=34) | 0.79 (n=34) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 1 | 40 | 1 | 227.779 (n=40) | 0.80 (n=40) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 2 | 40 | 0 | 235.904 (n=40) | 0.72 (n=40) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 3 | 38 | 1 | 251.504 (n=38) | 0.68 (n=38) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 4 | 36 | 2 | 243.730 (n=36) | 0.69 (n=36) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 5 | 35 | 2 | 256.081 (n=35) | 0.69 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 6 | 35 | 1 | 267.314 (n=35) | 0.71 (n=35) | - (n=0) |
| river_discharge_cfs | seasonal_naive | 7 | 34 | 1 | 257.305 (n=34) | 0.94 (n=34) | - (n=0) |
<!-- results:end -->
