# Weather Dashboard Application

A command-line Weather Dashboard Application developed in Python that allows users to fetch and manage weather information using the WeatherAPI service.

---

## Features

- Current Weather
- 5-Day Weather Forecast
- Historical Weather
- Weather Alerts
- Search Cities
- Detect Current Location (IP Based)
- Compare Weather Between Two Cities
- Save Favourite Cities
- Export Weather Report to CSV
- Temperature Conversion (Celsius/Fahrenheit)
- API Response Caching
- Command Line Interface (CLI)
- Error Handling

---

## Project Structure

```
week6-weather-dashboard/

│
├── weather_app/
│   ├── __init__.py
│   ├── config.py
│   ├── weather_api.py
│   ├── weather_parser.py
│   ├── weather_display.py
│   └── main.py
│
├── data/
│   ├── cache/
│   └── favorites.json
│
├── tests/
│   ├── test_api.py
│   ├── test_parser.py
│   └── test_display.py
│
├── requirements.txt
├── .env.example
├── README.md
└── .gitignore
```

---

## Technologies Used

- Python 3
- WeatherAPI
- Requests
- Python Dotenv
- Pytest

---

## Installation

1. Clone the repository.

```
git clone <repository_url>
```

2. Open the project directory.

```
cd week6-weather-dashboard
```

3. Install dependencies.

```
pip install -r requirements.txt
```

4. Create a `.env` file.

```
WEATHER_API_KEY=YOUR_API_KEY
```

5. Run the application.

```
python weather_app/main.py
```

---

## Menu Options

1. Current Weather
2. 5-Day Forecast
3. Historical Weather
4. Search City
5. Weather Alerts
6. Compare Cities
7. Save Favourite City
8. View Favourite Cities
9. Export Weather Report
10. Detect Current Location
0. Exit

---

## Caching

The application stores API responses inside the `data/cache` directory to reduce unnecessary API requests.

---

## CSV Export

Weather reports can be exported to:

```
data/weather_report.csv
```

---

## Favorites

Favourite cities are stored in:

```
data/favorites.json
```

---

## Testing

Run all test files using:

```
pytest
```

---

## Author

Deeksha