from fastapi import APIRouter, Query
import requests

router = APIRouter(prefix="/weather", tags=["Weather"])

API_KEY = "13ffd01cb34c1d927e15e7dc3b1dab0d"  # Ta clé OpenWeather

@router.get("")  # <- pas de "/" ici
def get_weather(city: str = Query(..., description="Nom de la ville")):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=fr"
    response = requests.get(url).json()
    if "main" in response:
        return {
            "city": response["name"],
            "temperature": response["main"]["temp"],
            "description": response["weather"][0]["description"]
        }
    return {"error": response}
