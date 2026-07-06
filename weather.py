import requests


def get_coordinates(city):

    url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city}&count=1"
    )

    response = requests.get(url)
    data = response.json()

    if "results" not in data:
        return None

    place = data["results"][0]

    return place["latitude"], place["longitude"]


def get_weather(latitude, longitude):

    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    )

    response = requests.get(url)

    data = response.json()

    return data["current"]