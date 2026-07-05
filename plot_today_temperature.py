from datetime import datetime

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from open_meteo_hourly_weather import LATITUDE, LONGITUDE, TIMEZONE, fetch_today_hourly_weather


OUTPUT_FILE = "today_temperature.png"


def plot_today_temperature(data, output_file):
    hourly = data["hourly"]
    times = [datetime.fromisoformat(value) for value in hourly["time"]]
    temperatures = hourly["temperature_2m"]

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(times, temperatures, marker="o", linewidth=2, color="#2563eb")

    ax.set_title("Today's Hourly Temperature")
    ax.set_xlabel("Time")
    ax.set_ylabel("Temperature (°C)")
    ax.grid(True, linestyle="--", alpha=0.35)

    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(output_file, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    weather_data = fetch_today_hourly_weather(LATITUDE, LONGITUDE, TIMEZONE)
    plot_today_temperature(weather_data, OUTPUT_FILE)
    print(f"Saved graph to {OUTPUT_FILE}")
