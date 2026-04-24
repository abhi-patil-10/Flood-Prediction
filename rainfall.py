# main.py  (Rainfall Fetch)

import openmeteo_requests
import pandas as pd
import requests_cache
from retry_requests import retry
import numpy as np


def get_rainfall_data():

    # Setup API
    cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
    retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
    openmeteo = openmeteo_requests.Client(session=retry_session)

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 26.95,
        "longitude": 94.17,
        "hourly": "precipitation",
        "past_days": 3,
        "forecast_days": 1,
    }

    responses = openmeteo.weather_api(url, params=params)
    response = responses[0]

    hourly = response.Hourly()
    hourly_precipitation = hourly.Variables(0).ValuesAsNumpy()

    hourly_data = {
        "date": pd.date_range(
            start=pd.to_datetime(hourly.Time(), unit="s", utc=True),
            end=pd.to_datetime(hourly.TimeEnd(), unit="s", utc=True),
            freq=pd.Timedelta(seconds=hourly.Interval()),
            inclusive="left"
        )
    }

    hourly_data["precipitation"] = hourly_precipitation
    df = pd.DataFrame(data=hourly_data)

    rain_values = df["precipitation"].values

    Rainfall_24hr = np.sum(rain_values[-24:])
    Rainfall_48hr = np.sum(rain_values[-48:])
    Rainfall_72hr = np.sum(rain_values[-72:])

    return (
        round(Rainfall_24hr, 2),
        round(Rainfall_48hr, 2),
        round(Rainfall_72hr, 2)
    )