import requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
IP_LOCATION_URL = "https://ipapi.co/json/"


WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    56: "Light freezing drizzle",
    57: "Dense freezing drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    66: "Light freezing rain",
    67: "Heavy freezing rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    85: "Slight snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def get_json(url, params=None, timeout=10):
    try:
        response = requests.get(url, params=params, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise Exception(
            "Could not connect to the weather service. "
            "Check your internet connection."
        ) from e


def get_coordinates(city):
    data = get_json(
        GEOCODING_URL,
        params={
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json",
        },
    )

    results = data.get("results")

    if not results:
        raise Exception(f"City '{city}' was not found.")

    location = results[0]

    return (
        location["latitude"],
        location["longitude"],
        location["name"],
        location.get("country", ""),
    )


def get_forecast(latitude, longitude, city_name):
    data = get_json(
        FORECAST_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "weather_code,"
                "wind_speed_10m"
            ),
            "timezone": "auto",
        },
    )

    current = data.get("current")

    if not current:
        raise Exception("Weather data was not returned.")

    weather_code = current["weather_code"]

    return {
        "city": city_name,
        "temperature": round(current["temperature_2m"], 1),
        "feels_like": round(current["apparent_temperature"], 1),
        "humidity": current["relative_humidity_2m"],
        "wind": round(current["wind_speed_10m"], 1),
        "condition": WEATHER_CODES.get(
            weather_code,
            "Unknown weather condition"
        ),
    }


def get_weather_by_city(city):
    latitude, longitude, city_name, country = get_coordinates(city)
    display_name = f"{city_name}, {country}" if country else city_name
    return get_forecast(latitude, longitude, display_name)


def get_weather_by_location():
    location = get_json(IP_LOCATION_URL)

    latitude = location.get("latitude")
    longitude = location.get("longitude")
    city = location.get("city")
    country = location.get("country_name")

    if latitude is None or longitude is None:
        raise Exception("Your location could not be detected.")

    display_name = f"{city}, {country}" if city and country else city or "Your location"

    return get_forecast(latitude, longitude, display_name)
