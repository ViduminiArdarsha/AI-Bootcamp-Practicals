import requests
from langchain.tools import tool

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
TIMEZONE = "Asia/Colombo"

def geocode(place: str) -> tuple[float, float, str]:
    """Turn a place name into (latitude, longitude, the name the API matched).

    Returning the matched name matters: ask for "Polonnaruwa" and you get
    Polonnaruwa, but ask for something ambiguous and you want to know what it
    decided you meant.
    """
    results = requests.get(
        GEOCODE_URL,
        params={"name": place, "count": 1, "language": "en", "format": "json"},
        timeout=20,
    ).json().get("results")

    if not results:
        raise LookupError(f"Open-Meteo has no place called {place!r}")

    hit = results[0]
    return hit["latitude"], hit["longitude"], hit["name"]

@tool
def get_rainfall(district: str) -> str:
    """Get the rainfall in the last seven days for a Sri Lankan district in mm."""
    print (f"  >>> get_rainfall RAN (district={district!r})")

    lat, lon, name = geocode(district)
    daily = requests.get(
        FORECAST_URL,
        params={
            "latitude": lat,
            "longitude": lon,
            "daily": "precipitation_sum",
            "timezone": TIMEZONE,
            "past_days":7,
            "forecast_days":1
        },
        timeout=20,
    ).json()["daily"]

    week= daily["precipitation_sum"][:7]
    rainy = sum(1 for mm in week if mm >=1.0)

    return f"{name}: {sum(week):.1f} mm over the last 7 days, {rainy} rainy days."

if __name__== "__main__":
    print(get_rainfall.func("Polonnaruwa"))
    print(get_rainfall.func("Colombo"))
