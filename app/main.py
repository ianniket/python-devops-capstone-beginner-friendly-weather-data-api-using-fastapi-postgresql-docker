from fastapi import FastAPI, Depends, Query
from pydantic import BaseModel
from datetime import date
import httpx
from sqlalchemy.orm import Session

from app.database import get_db, engine, Base
from app.models import WeatherData


app = FastAPI(title="Weather Data API")


# create tables on startup
@app.on_event("startup")
def start_db():
    Base.metadata.create_all(bind=engine)


# DB session helper
def get_db_session():
    db = get_db()
    try:
        yield db
    finally:
        db.close()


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
def collect_weather(data: WeatherRequest):
    db = get_db()

    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={data.latitude}"
        f"&longitude={data.longitude}"
        f"&start_date={data.start_date}"
        f"&end_date={data.end_date}"
        "&hourly=temperature_2m"
    )

    response = httpx.get(url)
    result = response.json()

    times = result["hourly"]["time"]
    temps = result["hourly"]["temperature_2m"]

    count = 0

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

    return {
        "message": "Weather data collected",
        "records_saved": count,
    }


# get latest weather for a city
@app.get("/weather/{city}")
def get_latest_weather(city: str, db: Session = Depends(get_db_session)):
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
    db: Session = Depends(get_db_session),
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
