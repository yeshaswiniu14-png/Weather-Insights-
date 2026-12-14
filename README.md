# Weather-Insights-
Python project: live weather API → pandas analysis → matplotlib charts
A Python project that pulls **live weather data from an API**, saves a year of history to CSV, analyzes it with **pandas**, and turns it into charts with **matplotlib**.

Built as part of my journey toward a data analyst role.

## What it does

1. **Fetches live weather** for any city (current conditions and a 7-day forecast)
2. **Explains the forecast** in plain English: hottest day, warming or cooling trend, how many days are likely to be rainy
3. **Downloads one year of historical weather** and saves it to a CSV file
4. **Analyzes the data with pandas**: summary statistics, month-by-month tables, correlation
5. **Visualizes the results** with matplotlib

## Charts (Bengaluru, past 12 months)

![Temperature over the past year] <img width="1500" height="750" alt="bengaluru_temperature" src="https://github.com/user-attachments/assets/b445ad62-51cf-4cd8-8843-da590e97db59" />


![Monthly rainfall]<img width="1500" height="750" alt="bengaluru_rainfall" src="https://github.com/user-attachments/assets/a2a97e74-a55e-4c82-9dd5-3cb707069d58" />


![Distribution of daily highs]<img width="1500" height="750" alt="bengaluru_highs" src="https://github.com/user-attachments/assets/38f4516a-2549-42c4-b9d5-cd20a5ee6c1d" />


## Key findings

> Replace these with YOUR results from `py weather4_analyze.py`.

- **Hottest month:** MONTH (average high of XX.X °C)
- **Wettest month:** MONTH (XXX mm of rain)
- **Rainy days:** XX% of days had 1 mm or more of rain
- **Correlation between heat and rain:** X.XX, meaning SHORT EXPLANATION

## How to run

```
pip install -r requirements.txt

python weather3.py             # live weather + 7-day forecast with insights
python weather4_download.py    # download a year of history for a city
python weather4_analyze.py     # analysis with pandas
python weather5_charts.py      # charts (also saves PNG files)
```

## Project files

| File | What it does |
|---|---|
| `weather1.py` | First API call: current weather for one fixed city |
| `weather2.py` | Search any city using a geocoding API |
| `weather3.py` | 7-day forecast table with analyst-style insights |
| `weather4_download.py` | Downloads a year of daily history to `weather_history.csv` |
| `weather4_analyze.py` | pandas analysis: groupby, statistics, correlation |
| `weather5_charts.py` | matplotlib charts saved as PNG files |

## Skills demonstrated

- Calling REST APIs with `requests` and handling errors (no internet, unknown city, missing data)
- Reshaping JSON into pandas DataFrames
- Cleaning and grouping data (`groupby`, rolling averages, missing values)
- Turning numbers into insights written in plain language
- Data visualization

## Data source

Weather data by [Open-Meteo.com](https://open-meteo.com/). Used for non-commercial learning purposes.

## What I learned

- WRITE 2 OR 3 HONEST SENTENCES HERE. For example: how APIs return data, what a rolling average does, a bug you fixed.
