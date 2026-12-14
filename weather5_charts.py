# Weather App - Stage 5: turn a year of weather into charts
import pandas as pd
import matplotlib.pyplot as plt

FILE = "weather_history.csv"

try:
    df = pd.read_csv(FILE, parse_dates=["date"])
except FileNotFoundError:
    print(f"I can't find {FILE}. Run weather4_download.py first.")
    raise SystemExit

city = df["city"].iloc[0]
prefix = city.lower().replace(" ", "_")  # used in the saved file names

# ---------- Chart 1: temperature through the year ----------
# A 7-day rolling average smooths out day-to-day noise
df["high_avg7"] = df["temp_max"].rolling(7).mean()

fig1, ax1 = plt.subplots(figsize=(10, 5))
ax1.plot(df["date"], df["temp_max"], color="#FFA94D", alpha=0.45, label="Daily high")
ax1.plot(df["date"], df["temp_min"], color="#74C0FC", alpha=0.6, label="Daily low")
ax1.plot(df["date"], df["high_avg7"], color="#D9480F", linewidth=2.2, label="7-day average high")
ax1.set_title(f"{city}: temperature over the past year")
ax1.set_ylabel("Temperature (°C)")
ax1.legend()
ax1.grid(alpha=0.3)
fig1.autofmt_xdate()
fig1.tight_layout()
fig1.savefig(f"{prefix}_temperature.png", dpi=150)

# ---------- Chart 2: rainfall per month ----------
df["month"] = df["date"].dt.strftime("%Y-%m")
monthly_rain = df.groupby("month")["rain_mm"].sum()
wettest = monthly_rain.idxmax()

# Highlight the wettest month in a darker blue
bar_colors = ["#1C7ED6" if month == wettest else "#A5D8FF" for month in monthly_rain.index]

fig2, ax2 = plt.subplots(figsize=(10, 5))
ax2.bar(monthly_rain.index, monthly_rain.values, color=bar_colors)
ax2.set_title(f"{city}: monthly rainfall (wettest month: {wettest})")
ax2.set_ylabel("Rainfall (mm)")
ax2.tick_params(axis="x", rotation=45)
ax2.grid(axis="y", alpha=0.3)
fig2.tight_layout()
fig2.savefig(f"{prefix}_rainfall.png", dpi=150)

# ---------- Chart 3: how are daily highs distributed? ----------
mean_high = df["temp_max"].mean()

fig3, ax3 = plt.subplots(figsize=(10, 5))
ax3.hist(df["temp_max"].dropna(), bins=15, color="#FFC078", edgecolor="white")
ax3.axvline(mean_high, color="#D9480F", linestyle="--", linewidth=2, label=f"Average: {mean_high:.1f}°C")
ax3.set_title(f"{city}: how hot do the days get?")
ax3.set_xlabel("Daily high (°C)")
ax3.set_ylabel("Number of days")
ax3.legend()
ax3.grid(axis="y", alpha=0.3)
fig3.tight_layout()
fig3.savefig(f"{prefix}_highs.png", dpi=150)

print(f"Saved 3 charts: {prefix}_temperature.png, {prefix}_rainfall.png, {prefix}_highs.png")
print("Weather data by Open-Meteo.com")

plt.show()