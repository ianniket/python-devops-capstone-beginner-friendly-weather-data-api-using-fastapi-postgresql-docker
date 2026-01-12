# Weather API Project

## About
This is my weather API project made using FastAPI and PostgreSQL. I learned to use Docker for this project. The API collects historical weather data from Open-Meteo API and stores it in database.

## What I Used
- FastAPI - for making the API
- PostgreSQL - database to store weather information
- Docker - to run everything in containers
- Open-Meteo API - to get weather data

## How to Run

You need Docker installed on your computer.

Steps:
1. Open terminal in project folder
2. Run this command:
```
docker-compose up --build
```
3. Open browser and go to http://localhost:8000/docs

## What the API Does

You can collect weather data from Open-Meteo and query it by city.

**Endpoints:**
- POST /weather/collect - collect weather data for a city
- GET /weather/{city} - get latest weather for a city
- GET /weather/{city}/history - get weather history for a city
- GET /health - check if API is running

## Database

The weather_data table has these fields:
- id
- city
- latitude
- longitude
- timestamp
- temperature

## Notes
This project was created as part of my DevOps learning. I learned about FastAPI, PostgreSQL and Docker containerization.
