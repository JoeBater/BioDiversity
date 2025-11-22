# weather_client.py
import requests

class Weather:
    def __init__(self, latitude: float, longitude: float):
        self.latitude = latitude
        self.longitude = longitude
        self.base_url = "https://api.open-meteo.com/v1/forecast"

    def get_daily_weather(self):
        params = {
            "latitude": self.latitude,
            "longitude": self.longitude,
            "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum", "windspeed_10m_max"],
            "timezone": "auto"
        }
        response = requests.get(self.base_url, params=params)
        response.raise_for_status()
        return response.json()

    def get_hourly_weather(self):
        params = {
            "latitude": self.latitude,
            "longitude": self.longitude,
            "hourly": [
                "temperature_2m",
                "precipitation",
                "windspeed_10m",
                "cloudcover",
                "visibility"
            ],
            "timezone": "auto"
        }
        response = requests.get(self.base_url, params=params)
        response.raise_for_status()
        return response.json()
    
    def recommend_flight_time(self):
        weather_data = self.get_hourly_weather()
        suitable_hours = []
        for hour, temp, wind, precip in zip(
            weather_data['hourly']['time'],
            weather_data['hourly']['temperature_2m'],
            weather_data['hourly']['windspeed_10m'],
            weather_data['hourly']['precipitation']
        ):
            if 15 <= temp <= 25 and wind <= 10 and precip == 0:
                suitable_hours.append(hour)
        return suitable_hours