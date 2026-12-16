# Weather & Air Quality Intelligence Dashboard

A Python Flask web application that provides real-time weather information, air quality data, and a seven-day temperature forecast for cities around the world.

The dashboard combines multiple APIs with interactive charts and maps to provide a comprehensive weather experience.

## Features

- **City Search:** Search for cities around the world.
- **Current Weather:** View temperature, feels-like temperature, humidity, and weather conditions.
- **Air Quality Monitoring:** View US AQI, PM2.5, and PM10 measurements.
- **7-Day Forecast:** Explore upcoming maximum and minimum temperatures.
- **Interactive Charts:** Visualise temperature trends using Chart.js.
- **Interactive Maps:** View searched locations using Leaflet.js and OpenStreetMap.
- **Weather-Based Themes:** Background colours adapt to weather conditions.
- **Custom Weather Markers:** Display weather icons directly on the map.
- **Loading Animation:** Visual feedback while retrieving weather information.
- **Error Handling:** Handle invalid cities, incomplete API responses, and network errors.
- **Responsive Design:** Supports desktop and mobile screens.

## Technologies Used

- Python
- Flask
- Requests
- HTML5
- CSS3
- JavaScript
- Jinja2
- Chart.js
- Leaflet.js
- Open-Meteo API
- OpenStreetMap

## APIs and External Services

- [Open-Meteo Weather API](https://open-meteo.com/)
- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api)
- [Open-Meteo Air Quality API](https://open-meteo.com/en/docs/air-quality-api)
- [OpenStreetMap](https://www.openstreetmap.org/)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/arshnachezhien/CustomAPIWebsite.git
cd CustomAPIWebsite
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install flask requests
```

### 5. Run the application

```bash
python main.py
```

### 6. Open in your browser

Visit:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
CustomAPIWebsite/
│
├── main.py
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── requirements.txt
└── README.md
```

## Learning Outcomes

This project helped me gain practical experience with:

- Integrating multiple REST APIs.
- Processing JSON responses in Python.
- Building reusable Python functions.
- Handling API errors and validating external data.
- Passing Python data into HTML using Jinja2.
- Creating interactive charts with JavaScript.
- Integrating third-party mapping libraries.
- Building responsive web interfaces.

## Acknowledgements

Weather and air quality data provided by Open-Meteo.

Map data © OpenStreetMap contributors.

---

**Developed as part of my Python portfolio projects.**
## Dashboard Preview

![Weather & Air Quality Dashboard](screenshots/screenshot.png)