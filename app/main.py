from fastapi import FastAPI, Depends, Query, HTTPException
from pydantic import BaseModel
from datetime import date
import httpx
from sqlalchemy.orm import Session
from contextlib import asynccontextmanager

from app.database import get_db, engine, Base
from app.models import WeatherData


# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: create tables
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown: cleanup if needed


app = FastAPI(title="Weather Data API", lifespan=lifespan)


@app.get("/")
def home():
    return {"message": "Weather API running"}


@app.get("/health")
def health():
    return {"status": "ok"}


# request body model
class WeatherRequest(BaseModel):
    city: str
    latitude: float
    longitude: float
    start_date: date
    end_date: date


# collect weather data from Open-Meteo and store in DB
@app.post("/weather/collect")
def collect_weather(data: WeatherRequest, db: Session = Depends(get_db)):
    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={data.latitude}"
        f"&longitude={data.longitude}"
        f"&start_date={data.start_date}"
        f"&end_date={data.end_date}"
        "&hourly=temperature_2m"
    )

    try:
        response = httpx.get(url, timeout=30.0)
        response.raise_for_status()
        result = response.json()
    except httpx.HTTPError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch weather data from Open-Meteo API: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error while fetching weather data: {str(e)}"
        )

    # Validate response structure
    if "hourly" not in result:
        raise HTTPException(
            status_code=500,
            detail="Invalid API response: missing 'hourly' data"
        )
    
    hourly_data = result.get("hourly", {})
    times = hourly_data.get("time")
    temps = hourly_data.get("temperature_2m")

    if not times or not temps:
        raise HTTPException(
            status_code=500,
            detail="Invalid API response: missing time or temperature data"
        )

    count = 0

    try:
        for i in range(len(times)):
            record = WeatherData(
                city=data.city,
                latitude=data.latitude,
                longitude=data.longitude,
                timestamp=times[i],
                temperature=temps[i],
            )

            db.add(record)
            count += 1

        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Database error: {str(e)}"
        )

    return {
        "message": "Weather data collected",
        "records_saved": count,
    }


# get latest weather for a city
@app.get("/weather/{city}")
def get_latest_weather(city: str, db: Session = Depends(get_db)):
    record = (
        db.query(WeatherData)
        .filter(WeatherData.city == city)
        .order_by(WeatherData.timestamp.desc())
        .first()
    )

    if not record:
        return {"message": "No data found for this city"}

    return {
        "city": record.city,
        "latitude": record.latitude,
        "longitude": record.longitude,
        "timestamp": record.timestamp,
        "temperature": record.temperature,
    }


# get weather history for a city
@app.get("/weather/{city}/history")
def get_weather_history(
    city: str,
    start_date: date | None = Query(None),
    end_date: date | None = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(WeatherData).filter(WeatherData.city == city)

    if start_date:
        query = query.filter(WeatherData.timestamp >= start_date)

    if end_date:
        query = query.filter(WeatherData.timestamp <= end_date)

    records = query.order_by(WeatherData.timestamp.asc()).all()

    if not records:
        return {"message": "No data found"}

    return [
        {
            "city": r.city,
            "latitude": r.latitude,
            "longitude": r.longitude,
            "timestamp": r.timestamp,
            "temperature": r.temperature,
        }
        for r in records
    ]
