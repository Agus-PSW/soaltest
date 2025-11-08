from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import os, requests
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

# CORS: izinkan frontend dan LLM lokal
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ubah sesuai domain lokal Anda
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

@app.get("/")
def root():
    return {"message": "LLM Maps API is running!"}

@app.get("/places")
def get_places(query: str = Query(..., description="Query tempat, misal: kafe di Bandung"),
               location: str = "-6.9175,107.6191", radius: int = 5000):
    """Cari tempat menggunakan Google Places API"""
    endpoint = "https://maps.googleapis.com/maps/api/place/textsearch/json"
    params = {
        "query": query,
        "location": location,
        "radius": radius,
        "key": GOOGLE_MAPS_API_KEY
    }
    response = requests.get(endpoint, params=params)
    results = response.json().get("results", [])

    data = []
    for place in results:
        place_info = {
            "name": place["name"],
            "address": place.get("formatted_address"),
            "rating": place.get("rating"),
            "maps_link": f"https://www.google.com/maps/place/?q=place_id:{place['place_id']}"
        }
        data.append(place_info)

    return {"results": data}
