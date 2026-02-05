import requests
import os

class WeatherTool:
    def get_weather(self, city: str):
        try:
            url = "https://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": city,
                "appid": os.getenv("OPENWEATHER_API_KEY"),
                "units": "metric"
            }
            r = requests.get(url, params=params)
            r.raise_for_status()
            data = r.json()
            return {
                "city": city,
                "temp": data["main"]["temp"],
                "description": data["weather"][0]["description"]
            }
        except Exception as e:
            print(f"Error in WeatherTool.get_weather: {e}")
            return {"error": str(e)}