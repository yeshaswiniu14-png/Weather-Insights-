# Weather App - Stage 4b: analyze a year of weather with pandas
import pandas as pd

FILE = "weather_history.csv"

try:
    df = pd.read_csv(FILE, parse_dates=["date"])
except FileNotFoundError:
    print(f"I can't find {FILE}. Run weather4_download.py first.")
    raise SystemExit

city = df["city"].iloc[0]
first_day = df["date"].min().strftime("%d %b %Y")
last_day = df["date"].max().strftime("%d %b %Y")

print(f"===== {city.upper()}: {len(df)} days, {first_day} to {last_day} =====")

# 1. Look at the data
print("\n--- First 5 rows ---")
print(df.head())

print("\n--- Summary statistics ---")
print(df[["temp_max", "temp_min", "rain_mm", "wind_max"]].describe().round(1))

print("\n--- Missing values per column ---")
print(df.isna().sum())

# 2. Group by month
df["month"] = df["date"].dt.strftime("%Y-%m")

monthly = df.groupby("month").agg(
    avg_high=("temp_max", "mean"),
    avg_low=("temp_min", "mean"),
    total_rain=("rain_mm", "sum"),
    rainy_days=("rain_mm", lambda s: (s >= 1).sum()),
).round(1)

print("\n--- Month by month ---")
print(monthly)

# 3. Insights
hottest = df.loc[df["temp_max"].idxmax()]
coldest = df.loc[df["temp_min"].idxmin()]
wettest = df.loc[df["rain_mm"].idxmax()]
rainy_days = (df["rain_mm"] >= 1).sum()

print("\n===== WHAT THIS MEANS =====")
print(f"* Hottest day: {hottest['date']:%d %b %Y} at {hottest['temp_max']:.1f} degrees C")
print(f"* Coldest night: {coldest['date']:%d %b %Y} at {coldest['temp_min']:.1f} degrees C")
print(f"* Wettest day: {wettest['date']:%d %b %Y} with {wettest['rain_mm']:.1f} mm of rain")
print(f"* Hottest month on average: {monthly['avg_high'].idxmax()} ({monthly['avg_high'].max():.1f} degrees C)")
print(f"* Wettest month: {monthly['total_rain'].idxmax()} ({monthly['total_rain'].max():.1f} mm)")
print(f"* Rainy days (1 mm or more): {rainy_days} of {len(df)} ({rainy_days / len(df):.0%})")
print(f"* Total rainfall for the year: {df['rain_mm'].sum():.0f} mm")

# 4. Correlation: do hotter days tend to be drier?
corr = df["temp_max"].corr(df["rain_mm"])
print(f"* Correlation between daily high and rainfall: {corr:.2f}")
if corr < -0.3:
    print("  (Hotter days tend to be drier.)")
elif corr > 0.3:
    print("  (Hotter days tend to be wetter.)")
else:
    print("  (No strong link between heat and rain here.)")