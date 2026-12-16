import requests
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])

def home():
    latitude = None
    longitude = None
    city = None
    country = None
    temperature = None
    condition = None
    weather_icon = None
    forecast = None
    feels_like = None
    humidity = None
    aqi = None
    aqi_status = None
    pm25 = None
    pm10 = None
    error_message = None

    if request.method == "POST":
        city_name = request.form.get("city", "").strip()
        if not city_name:
            error_message = "Please enter a city name."
        location_data = get_coordinates(city_name) if city_name else None
        if location_data:
            latitude, longitude, city, country = location_data

            weather_data = get_weather(latitude, longitude)
            air_quality_data = get_air_quality(latitude, longitude)

            if weather_data and air_quality_data:
                current_weather = weather_data["current"]
                daily_weather = weather_data["daily"]
                current_air = air_quality_data["current"]

                forecast = list(zip(
                    daily_weather["time"],
                    daily_weather["temperature_2m_max"],
                    daily_weather["temperature_2m_min"]
                ))

                temperature = current_weather["temperature_2m"]
                weather_code = current_weather["weather_code"]

                if weather_code == 0:
                    condition = "Clear sky"
                    weather_icon = "☀️"
                elif weather_code == 1:
                    condition = "Mainly clear"
                    weather_icon = "🌤️"
                elif weather_code == 2:
                    condition = "Partly cloudy"
                    weather_icon = "⛅"
                elif weather_code == 3:
                    condition = "Overcast"
                    weather_icon = "☁️"
                elif weather_code in [45, 48]:
                    condition = "Fog"
                    weather_icon = "🌫️"
                elif weather_code in [51, 53, 55, 56, 57]:
                    condition = "Drizzle"
                    weather_icon = "🌦️"
                elif weather_code in [61, 63, 65, 66, 67, 80, 81, 82]:
                    condition = "Rain"
                    weather_icon = "🌧️"
                elif weather_code in [71, 73, 75, 77, 85, 86]:
                    condition = "Snow"
                    weather_icon = "❄️"
                elif weather_code in [95, 96, 99]:
                    condition = "Thunderstorm"
                    weather_icon = "⛈️"
                else:
                    condition = "Unknown"
                    weather_icon = "🌡️"

                feels_like = current_weather["apparent_temperature"]
                humidity = current_weather["relative_humidity_2m"]

                aqi = current_air["us_aqi"]

                if aqi <= 50:
                    aqi_status = "Good"
                elif aqi <= 100:
                    aqi_status = "Moderate"
                elif aqi <= 150:
                    aqi_status = "Unhealthy for Sensitive Groups"
                elif aqi <= 200:
                    aqi_status = "Unhealthy"
                elif aqi <= 300:
                    aqi_status = "Very Unhealthy"
                else:
                    aqi_status = "Hazardous"

                pm25 = current_air["pm2_5"]
                pm10 = current_air["pm10"]

            else:
                error_message = "Weather service is temporarily unavailable. Please try again later."


        elif city_name:

            error_message = "City not found. Please enter a valid city name."
    return render_template(
        "index.html",
        latitude=latitude,
        longitude=longitude,
        city=city,
        country=country,
        temperature=temperature,
        condition=condition,
        weather_icon=weather_icon,
        error_message=error_message,
        forecast=forecast,
        feels_like=feels_like,
        humidity=humidity,
        aqi=aqi,
        aqi_status=aqi_status,
        pm25=pm25,
        pm10=pm10
    )


# API request

def get_coordinates(city_name):
    try:
        response = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city_name},
            timeout=15
        )
    except requests.exceptions.RequestException:
        return None
    if response.status_code != 200:
        return None

    data = response.json()

    if not isinstance(data, dict):
        return None

    results = data.get("results")

    if not results:
        return None

    city_data = results[0]

    required_fields = ["latitude", "longitude", "name", "country"]

    if not all(field in city_data for field in required_fields):
        return None

    latitude = city_data["latitude"]
    longitude = city_data["longitude"]
    city = city_data["name"]
    country = city_data["country"]

    return latitude, longitude, city, country
def get_weather(latitude, longitude):
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code",
        "daily": "temperature_2m_max,temperature_2m_min",
        "timezone": "auto"
    }

    try:
        weather_response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params=weather_params,
            timeout=15
        )
    except requests.exceptions.RequestException:
        return None

    if weather_response.status_code != 200:
        return None

    data = weather_response.json()

    if not isinstance(data, dict):
        return None

    current = data.get("current")
    daily = data.get("daily")

    if not isinstance(current, dict) or not isinstance(daily, dict):
        return None

    required_current = [
        "temperature_2m",
        "relative_humidity_2m",
        "apparent_temperature",
        "weather_code"
    ]

    required_daily = [
        "time",
        "temperature_2m_max",
        "temperature_2m_min"
    ]

    if not all(field in current and current[field] is not None
               for field in required_current):
        return None

    if not all(field in daily and daily[field] is not None
               for field in required_daily):
        return None

    return data
def get_air_quality(latitude, longitude):
    air_quality_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "us_aqi,pm2_5,pm10",
        "timezone": "auto"
    }

    try:
        air_quality_response = requests.get(
            "https://air-quality-api.open-meteo.com/v1/air-quality",
            params=air_quality_params,
            timeout=15
        )
    except requests.exceptions.RequestException:
        return None

    if air_quality_response.status_code != 200:
        return None

    data = air_quality_response.json()

    if not isinstance(data, dict):
        return None

    current = data.get("current")

    if not isinstance(current, dict):
        return None

    required_fields = ["us_aqi", "pm2_5", "pm10"]

    if not all(field in current and current[field] is not None
               for field in required_fields):
        return None

    return data

if __name__ == "__main__":
    app.run(debug=True)

