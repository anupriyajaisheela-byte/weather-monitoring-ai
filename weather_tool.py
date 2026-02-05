
import os
import requests
from datetime import datetime, timedelta

API_KEY = os.getenv("fdf5edb6e64c11d714ba780efe7b84b3")


def get_weather(city: str, day: str):
    url = "https://api.openweathermap.org/data/2.5/weather?q=Chennai&appid=fdf5edb6e64c11d714ba780efe7b84b3&units=metric"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    r = requests.get(url, params=params)
    data = r.json()

    if r.status_code != 200:
        return "Error fetching weather data"

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    return f"Weather in {city.title()} ({day}): {temp}°C, {desc}"
