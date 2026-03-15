"""
Weather Agent - Fetches weather information from Open-Meteo API

This agent accepts a city name, calls the Open-Meteo API,
and returns the current temperature and weather description.

Note: Open-Meteo is a free API that does NOT require an API key.
"""

import os
import requests


def get_weather(city_name):
    """
    Fetches the current weather for a given city using Open-Meteo API.

    Open-Meteo is a free, open-source weather API that doesn't require
    an API key. It uses a two-step process:
    1. Convert city name to coordinates using geocoding
    2. Get weather data for those coordinates

    Args:
        city_name (str): The name of the city to get weather for

    Returns:
        dict: A dictionary containing temperature and weather information,
              or an error message if the request fails
    """
    # Open-Meteo doesn't require an API key, but we structure it the same way

    # Step 1: Get coordinates for the city using Open-Meteo's Geocoding API
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"

    geocoding_params = {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        # Make request to geocoding API
        geo_response = requests.get(geocoding_url, params=geocoding_params, timeout=10)

        if geo_response.status_code != 200:
            return {
                "success": False,
                "error": f"Geocoding request failed with status code: {geo_response.status_code}"
            }

        geo_data = geo_response.json()

        # Check if any results were found
        if "results" not in geo_data or len(geo_data["results"]) == 0:
            return {
                "success": False,
                "error": f"City '{city_name}' not found. Please check the spelling."
            }

        # Extract coordinates from the first result
        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]
        city = location.get("name", city_name)
        country = location.get("country", "")

        # Step 2: Get weather data using the coordinates
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current_weather": "true",
            "temperature_unit": "celsius"
        }

        weather_response = requests.get(weather_url, params=weather_params, timeout=10)

        if weather_response.status_code != 200:
            return {
                "success": False,
                "error": f"Weather request failed with status code: {weather_response.status_code}"
            }

        weather_data = weather_response.json()

        # Extract current weather information
        current = weather_data.get("current_weather", {})

        # Map WMO weather codes to descriptions
        weather_code = current.get("weathercode", 0)
        weather_description = get_weather_description(weather_code)

        result = {
            "success": True,
            "city": city,
            "country": country,
            "temperature": current.get("temperature"),
            "windspeed": current.get("windspeed"),
            "weathercode": weather_code,
            "description": weather_description
        }

        return result

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "Request timed out. Please try again."
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": f"Network error: {str(e)}"
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"An error occurred: {str(e)}"
        }


def get_weather_description(code):
    """
    Converts WMO weather code to human-readable description.

    Args:
        code (int): WMO weather code

    Returns:
        str: Human-readable weather description
    """
    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Foggy",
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
        71: "Slight snow fall",
        73: "Moderate snow fall",
        75: "Heavy snow fall",
        77: "Snow grains",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        85: "Slight snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail"
    }

    return weather_codes.get(code, f"Weather code: {code}")


def format_weather_response(weather_data):
    """
    Formats the weather data into a user-friendly string.

    Args:
        weather_data (dict): The weather data from get_weather()

    Returns:
        str: A formatted string with weather information
    """
    if not weather_data.get("success"):
        return f"Error: {weather_data.get('error', 'Unknown error')}"

    # Format the response in a readable way
    response = f"""
Weather in {weather_data['city']}, {weather_data['country']}:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🌡️  Temperature: {weather_data['temperature']}°C

☁️  Conditions: {weather_data['description']}

💨  Wind Speed: {weather_data['windspeed']} km/h
"""
    return response


if __name__ == "__main__":
    # Simple test to verify the agent works
    print("Testing Weather Agent...")
    try:
        result = get_weather("London")
        print(format_weather_response(result))
    except Exception as e:
        print(f"Error: {e}")