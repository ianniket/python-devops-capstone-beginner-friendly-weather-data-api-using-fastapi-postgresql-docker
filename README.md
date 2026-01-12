# Weather API Project

## About
This is my weather API project made using FastAPI and PostgreSQL. I learned to use Docker for this project.

## What I Used
- FastAPI - for making the API
- PostgreSQL - database to store weather information
- Docker - to run everything in containers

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

You can add, view, update and delete weather data.

**Endpoints:**
- POST /weather/ - add weather data
- GET /weather/ - see all weather data
- GET /weather/{id} - get one weather record
- PUT /weather/{id} - update weather record
- DELETE /weather/{id} - delete weather record

## Database

The weather table has these fields:
- id
- city
- temperature
- humidity
- description
- timestamp

## Notes
This project was created as part of my DevOps learning. I learned about FastAPI, PostgreSQL and Docker containerization.
