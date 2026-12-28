import requests


# STEP 1: Find latitude and longitude using city name
def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        return None

    location = data["results"][0]

    latitude = location["latitude"]
    longitude = location["longitude"]

    return latitude, longitude


# STEP 2: Fetch weather using coordinates
def get_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    return data["current"]


# STEP 3: Main program
def main():

    city = input("Enter city name: ")

    try:
        coordinates = get_coordinates(city)

        if coordinates is None:
            print("City not found!")
            return

        latitude, longitude = coordinates

        print(f"\nFetching weather for {city}...")

        weather = get_weather(latitude, longitude)

        print("\n------ WEATHER REPORT ------")
        print("City:", city)
        print("Latitude:", latitude)
        print("Longitude:", longitude)
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")
        print("----------------------------")

    except requests.RequestException as e:
        print("API Error:", e)


# STEP 4: Run program
if __name__ == "__main__":
    main()


