import openmeteo_requests
import pandas as pd
import requests
import requests_cache
from retry_requests import retry

# Setup the Open-Meteo API client with cache and retry on error
cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
openmeteo = openmeteo_requests.Client(session = retry_session)

# Function to get coordinates for a given city using Nominatim API
def get_coordinates(city:str):
	url = "https://nominatim.openstreetmap.org/search"
	params = {
		"q": city,
		"format": "json",
		"limit": 1,
	}

	headers = {
		"User-Agent": "SupraBrokers-Django-App"
	}

	response = requests.get(url, params=params, headers=headers, timeout=5)
	data = response.json()
	if not data:
		return None

	return float(data[0]['lat']), float(data[0]['lon'])


# Function to get weather data for given latitude and longitude
def get_weather(lat:float, lon:float):
	url = "https://api.open-meteo.com/v1/forecast"
	params = {
		"latitude": lat,
		"longitude": lon,
		"current": ["temperature_2m", "relative_humidity_2m", "wind_speed_10m"],
	}
	responses = openmeteo.weather_api(url, params=params)

	response = responses[0]

	current = response.Current()
	current_temperature_2m = round(current.Variables(0).Value(), 2)
	current_relative_humidity_2m = round(current.Variables(1).Value(), 2)
	current_wind_speed_10m = round(current.Variables(2).Value(), 2)

	return {
		"temperature": current_temperature_2m,
		"humidity": current_relative_humidity_2m,
		"wind_speed": current_wind_speed_10m,
	}


def get_weather_for_city(city:str):
	coordinates = get_coordinates(city)
	if not coordinates:
		return None
	lat, lon = coordinates
	weather = get_weather(lat, lon)
	return weather