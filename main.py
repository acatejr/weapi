from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
from fastapi.routing import APIRoute

class WeatherItem(BaseModel):
    city: Optional[str] = None
    temperature: Optional[float] = None
    humidity: Optional[float] = None

app = FastAPI(version="1.0")

CITIES = {
    "New York": {"temperature": 20, "humidity": 60},
    "Los Angeles": {"temperature": 25, "humidity": 50},
    "Chicago": {"temperature": 15, "humidity": 70},
    "Houston": {"temperature": 30, "humidity": 80},
    "Phoenix": {"temperature": 35, "humidity": 40}
}

@app.get("/")
async def index():
    endpoints = []
    for route in app.routes:
         if isinstance(route, APIRoute):
                endpoints.append({
                    "path": route.path,
                    "methods": route.methods
                })

    return {
        "available_cities": list(CITIES.keys()),
        "endpoints": endpoints,
        "message": "Weather API is running.",
        "version": f"{app.version}"
    }

    return {"message": "Hello World"}

@app.post("/weather/{city}")
async def weather(city: Optional[str] = None):
        return ""

def main():
    print("Hello from weapi!")


if __name__ == "__main__":
    main()
