import requests

WEATHER_CODES: dict[int, str] = {
    0: "clear sky",
    1: "mainly clear",
    2: "partly cloudy",
    3: "overcast",
    45: "fog",
    48: "freezing fog",
    51: "light drizzle",
    53: "drizzle",
    55: "heavy drizzle",
    56: "light freezing drizzle",
    57: "heavy freezing drizzle",
    61: "light rain",
    63: "rain",
    65: "heavy rain",
    66: "light freezing rain",
    67: "heavy freezing rain",
    71: "light snow",
    73: "snow",
    75: "heavy snow",
    77: "snow grains",
    80: "light rain showers",
    81: "rain showers",
    82: "violent rain showers",
    85: "light snow showers",
    86: "heavy snow showers",
    95: "thunderstorm",
    96: "thunderstorm with light hail",
    99: "thunderstorm with heavy hail",
}

def describe_weather(code: int) -> str:
    return WEATHER_CODES.get(code, "unknown")

def weather_api(city: str)-> str:
    """Fetches the current weather for the given city

        Args:
            city: name of city to fetch weather for (example: "Delft", "Amsterdam")
        Returns:
            Current weather for the given city and temperature (example: "overcast and temperature is 10.3°C")
    """

    response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1},
        timeout=10,
    )
    geo_data = response.json()
    if "results" not in geo_data:
        raise ValueError(f"City not found: {city}. Check the spelling or try a nearby larger city.")
    params = {
    	"latitude": response.json()['results'][0]['latitude'],
    	"longitude": response.json()['results'][0]['longitude'],
    	"current":"temperature_2m,weather_code"
    }

    temp_response = requests.get(
        url="https://api.open-meteo.com/v1/forecast",
        params=params,
        timeout=10,
    )
    data = temp_response.json()
    temperature = data["current"]["temperature_2m"]
    code = data["current"]["weather_code"]
    unit = data["current_units"]["temperature_2m"]
    weather = f"{describe_weather(code)} and Temperature is {temperature}{unit}"
    return weather
