import json
from urllib.parse import urlencode
from urllib.request import urlopen


LATITUDE = 37.5665
LONGITUDE = 126.9780
TIMEZONE = "Asia/Seoul"


def fetch_today_hourly_weather(latitude, longitude, timezone):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": ",".join(
            [
                "temperature_2m",
                "relative_humidity_2m",
                "precipitation_probability",
                "precipitation",
                "weather_code",
                "wind_speed_10m",
            ]
        ),
        "forecast_days": 1,
        "timezone": timezone,
    }

    request_url = f"{url}?{urlencode(params)}"
    with urlopen(request_url, timeout=10) as response:
        return json.load(response)


def print_hourly_weather(data):
    hourly = data["hourly"]

    for index, time in enumerate(hourly["time"]):
        print(
            f"{time} | "
            f"기온: {hourly['temperature_2m'][index]}°C | "
            f"습도: {hourly['relative_humidity_2m'][index]}% | "
            f"강수확률: {hourly['precipitation_probability'][index]}% | "
            f"강수량: {hourly['precipitation'][index]}mm | "
            f"풍속: {hourly['wind_speed_10m'][index]}km/h | "
            f"날씨코드: {hourly['weather_code'][index]}"
        )


if __name__ == "__main__":
    weather_data = fetch_today_hourly_weather(LATITUDE, LONGITUDE, TIMEZONE)
    print_hourly_weather(weather_data)
