#!/usr/bin/env python3
import argparse
import json
import sys
import urllib.request
import urllib.error


API_URL = "https://wttr.in"


def get_weather(city: str, forecast: bool = False) -> str:
    params = {"format": "j1"} if not forecast else {"m": ""}
    query = f"{API_URL}/{city}?{'&'.join(f'{k}={v}' for k, v in params.items())}"

    try:
        with urllib.request.urlopen(query, timeout=10) as resp:
            if forecast:
                return resp.read().decode("utf-8")
            data = json.loads(resp.read().decode("utf-8"))
            return _format_weather(data)
    except urllib.error.HTTPError as e:
        return f"Error: HTTP {e.code} - City not found?"
    except urllib.error.URLError:
        return "Error: Could not connect to weather service"
    except json.JSONDecodeError:
        return "Error: Invalid response from weather service"


def _format_weather(data: dict) -> str:
    current = data.get("current_condition", [{}])[0]
    location = data.get("nearest_area", [{}])[0]

    city = location.get("areaName", [{}])[0].get("value", "Unknown")
    region = location.get("region", [{}])[0].get("value", "")
    country = location.get("country", [{}])[0].get("value", "")

    temp = current.get("temp_C", "?")
    feels = current.get("FeelsLikeC", "?")
    desc = current.get("weatherDesc", [{}])[0].get("value", "?")
    humidity = current.get("humidity", "?")
    wind = current.get("windspeedKmph", "?")
    uv = current.get("uvIndex", "?")

    return (
        f"\n🌤  Weather in {city}, {region}, {country}\n"
        f"{'─' * 40}\n"
        f"  🌡  Temperature: {temp}°C (feels like {feels}°C)\n"
        f"  ☁️  Conditions: {desc}\n"
        f"  💧 Humidity: {humidity}%\n"
        f"  💨 Wind: {wind} km/h\n"
        f"  ☀️  UV Index: {uv}\n"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Weather CLI - Get current weather for any city"
    )
    parser.add_argument("city", nargs="?", default="", help="City name")
    parser.add_argument("-f", "--forecast", action="store_true", help="Show full forecast")

    args = parser.parse_args()

    if not args.city:
        parser.print_help()
        sys.exit(1)

    result = get_weather(args.city, forecast=args.forecast)
    print(result)


if __name__ == "__main__":
    main()
