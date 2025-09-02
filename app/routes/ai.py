import os
from fastapi import APIRouter
from pydantic import BaseModel
import requests
from dotenv import load_dotenv

load_dotenv() 

router = APIRouter(prefix="/ai", tags=["AI"])

HUGGINGFACE_API = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
HEADERS = {"Authorization": f"Bearer {os.getenv('HUGGINGFACE_TOKEN')}"}

class TextInput(BaseModel):
    text: str

@router.post("/summarize")
def summarize(data: TextInput):
    payload = {"inputs": data.text}
    response = requests.post(HUGGINGFACE_API, headers=HEADERS, json=payload)
    if response.status_code == 200:
        return {"summary": response.json()[0]["summary_text"]}
    else:
        return {"error": response.json()}
