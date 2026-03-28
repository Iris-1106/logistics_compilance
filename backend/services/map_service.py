import requests
from backend.config import Config


def geocode_address(address):
    # placeholder, use Google Maps Geocoding API with API key from config
    if not Config.GOOGLE_MAPS_API_KEY:
        return None

    url = "https://maps.googleapis.com/maps/api/geocode/json"
    resp = requests.get(url, params={"address": address, "key": Config.GOOGLE_MAPS_API_KEY})
    if resp.status_code != 200:
        return None
    data = resp.json()
    if data.get("status") != "OK" or not data.get("results"):
        return None
    return data["results"][0]
