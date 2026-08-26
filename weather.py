"""
Weather Module

Fetches current weather information using the OpenWeatherMap API.
Provides temperature, humidity, and weather descriptions.
"""

import requests
import logging
from typing import Dict, Optional
from config import (
    OPENWEATHER_API_KEY,
    OPENWEATHER_CITY,
    OPENWEATHER_UNITS,
    DEBUG_MODE,
    ENABLE_LOGGING,
    ENABLE_WEATHER
)

# Configure logging
if ENABLE_LOGGING:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
logger = logging.getLogger(__name__)


class WeatherService:
    """Handles weather data retrieval from OpenWeatherMap API."""

    def __init__(self):
        """Initialize the weather service."""
        self.api_key = OPENWEATHER_API_KEY
        self.city = OPENWEATHER_CITY
        self.units = OPENWEATHER_UNITS
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"

        if DEBUG_MODE:
            logger.info(f"Weather Service initialized for {self.city}")

    def get_weather(self, city: Optional[str] = None) -> Optional[Dict[str, str]]:
        """
        Fetch current weather for a city.

        Args:
            city (Optional[str]): City name (uses default if None)

        Returns:
            Optional[Dict[str, str]]: Weather data dictionary or None on error
        """
        if not ENABLE_WEATHER:
            logger.warning("Weather feature is disabled")
            return None

        target_city = city or self.city

        try:
            # Build API request parameters
            params = {
                'q': target_city,
                'appid': self.api_key,
                'units': self.units
            }

            # Make API request
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()

            # Parse JSON response
            data = response.json()

            # Extract weather information
            weather_data = {
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': round(data['main']['temp'], 1),
                'feels_like': round(data['main']['feels_like'], 1),
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'description': data['weather'][0]['description'],
                'main': data['weather'][0]['main'],
                'wind_speed': data['wind']['speed'],
                'units': self.units
            }

            logger.info(f"Weather fetched for {weather_data['city']}")
            return weather_data

        except requests.exceptions.RequestException as e:
            logger.error(f"Network error fetching weather: {e}")
            return None

        except KeyError as e:
            logger.error(f"Error parsing weather data: {e}")
            return None

        except Exception as e:
            logger.error(f"Unexpected error fetching weather: {e}")
            return None

    def format_weather_response(self, weather_data: Optional[Dict[str, str]]) -> str:
        """
        Format weather data into a human-readable response.

        Args:
            weather_data (Optional[Dict[str, str]]): Weather data dictionary

        Returns:
            str: Formatted weather response
        """
        if not weather_data:
            return "I'm sorry, I couldn't fetch the weather information right now."

        # Determine temperature unit
        temp_unit = "Celsius" if self.units == "metric" else "Fahrenheit"
        temp_symbol = "°C" if self.units == "metric" else "°F"
        wind_unit = "m/s" if self.units == "metric" else "mph"

        response = (
            f"The current weather in {weather_data['city']}, {weather_data['country']} is "
            f"{weather_data['description']}. "
            f"Temperature is {weather_data['temperature']}{temp_symbol}, "
            f"feels like {weather_data['feels_like']}{temp_symbol}. "
            f"Humidity is {weather_data['humidity']} percent, "
            f"and wind speed is {weather_data['wind_speed']} {wind_unit}."
        )

        return response

    def get_weather_response(self, city: Optional[str] = None) -> str:
        """
        Get formatted weather response in one call.

        Args:
            city (Optional[str]): City name (uses default if None)

        Returns:
            str: Formatted weather response
        """
        weather_data = self.get_weather(city)
        return self.format_weather_response(weather_data)

    def will_rain_today(self, city: Optional[str] = None) -> bool:
        """
        Check if rain is expected (based on current weather description).

        Args:
            city (Optional[str]): City name (uses default if None)

        Returns:
            bool: True if rain is expected, False otherwise
        """
        weather_data = self.get_weather(city)

        if not weather_data:
            return False

        rain_keywords = ['rain', 'drizzle', 'shower', 'thunderstorm']
        description = weather_data.get('description', '').lower()

        return any(keyword in description for keyword in rain_keywords)

    def get_temperature(self, city: Optional[str] = None) -> Optional[float]:
        """
        Get only the temperature for a city.

        Args:
            city (Optional[str]): City name (uses default if None)

        Returns:
            Optional[float]: Temperature or None on error
        """
        weather_data = self.get_weather(city)

        if weather_data:
            return weather_data['temperature']

        return None

    def set_default_city(self, city: str) -> None:
        """
        Set the default city for weather queries.

        Args:
            city (str): New default city name
        """
        self.city = city
        logger.info(f"Default city set to {city}")

    def set_units(self, units: str) -> None:
        """
        Set temperature units (metric or imperial).

        Args:
            units (str): 'metric' for Celsius or 'imperial' for Fahrenheit
        """
        if units in ['metric', 'imperial']:
            self.units = units
            logger.info(f"Temperature units set to {units}")
        else:
            logger.warning(f"Invalid units '{units}'. Use 'metric' or 'imperial'")


def create_weather_service() -> WeatherService:
    """
    Factory function to create a weather service instance.

    Returns:
        WeatherService: Configured weather service instance
    """
    return WeatherService()
