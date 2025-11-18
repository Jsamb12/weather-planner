import requests
import pandas as pd
import json

def get_forecast(lat: float, lon: float, days: int = 7) -> pd.DataFrame:
    """
    Fetches a daily weather forecast for the given latitude and longitude.
    Returns a DataFrame with date, max temp, min temp, rain probability and wind speed.
    """

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_max,temperature_2m_mean,temperature_2m_min,apparent_temperature_mean,precipitation_probability_mean,windspeed_10m_max",
        "timezone": "auto"
    }

    response = requests.get(url, params=params)
    # This means we have a Python dictionary, containing lists of equal length
    data = response.json()
    print(json.dumps(data, indent=2))

