# weather.py  (Weather Fetch)

import requests

API_KEY = "700afb805ef21f5b7bc34dbb23fa71b4"

def get_weather_data():

    lat = 26.86056
    lon = 94.25161

    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"

    response = requests.get(url).json()

    humidity = response.get("main", {}).get("humidity", 0)
    pressure = response.get("main", {}).get("pressure", 0)
    temp = response.get("main", {}).get("temp", 0)
    wind_speed = response.get("wind", {}).get("speed", 0)

    return humidity, pressure, temp, wind_speed