import os
from fastapi import APIRouter, Query
import requests

router = APIRouter(prefix="/weather", tags=["Weather"])

API_KEY = os.getenv("OPENWEATHER_API_KEY")

@router.get("")  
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
