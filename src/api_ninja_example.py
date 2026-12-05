# pip install requests
import requests
import pprint

response = requests.get(
    "https://api.api-ninjas.com/v1/geocoding?city=Zürich&country=CH",
    headers={"X-Api-Key": "1J8WGb2QpKuTgxydXGcS2FrWV9KPWYx80ziNboqV"},
    timeout=30,
)
response.raise_for_status()
pprint.pprint(response.json())

lat = response.json()[0]["latitude"]
long = response.json()[0]["longitude"]


response = requests.get(
    f"https://api.api-ninjas.com/v1/weather?lat={lat}&lon={long}",
    headers={"X-Api-Key": "1J8WGb2QpKuTgxydXGcS2FrWV9KPWYx80ziNboqV"},
    timeout=30,
)
response.raise_for_status()
pprint.pprint(response.json())
