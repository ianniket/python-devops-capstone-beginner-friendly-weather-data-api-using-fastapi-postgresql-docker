<<<<<<< HEAD
# Weather Data API

## Project Overview
This is a simple weather data API built using FastAPI and PostgreSQL. The project is containerized with Docker for easy deployment.

## Technologies Used
- **FastAPI**: For building the REST API
- **PostgreSQL**: Database for storing weather data
- **Docker**: For containerization
- **Docker Compose**: For managing multiple containers

## Project Structure
```
weather_api/
├── app/
│   ├── __init__.py
│   ├── main.py          # Main application file
│   ├── models.py        # Database models
│   └── database.py      # Database configuration
├── Dockerfile           # Docker configuration
├── docker-compose.yml   # Docker Compose configuration
└── requirements.txt     # Python dependencies
```

## Setup Instructions

### Prerequisites
- Docker installed on your system
- Docker Compose installed

### Running the Application
1. Clone this repository
2. Navigate to the project directory
3. Run the following command:
   ```bash
   docker-compose up --build
   ```
4. The API will be available at `http://localhost:8000`
5. Access the API documentation at `http://localhost:8000/docs`

## API Endpoints
- `POST /weather/` - Add new weather data
- `GET /weather/` - Get all weather records
- `GET /weather/{id}` - Get specific weather record by ID
- `PUT /weather/{id}` - Update weather record
- `DELETE /weather/{id}` - Delete weather record

## Features
- CRUD operations for weather data
- PostgreSQL database integration
- Dockerized application
- Auto-generated API documentation with Swagger UI

## Database Schema
The weather table contains:
- id (Primary Key)
- city (String)
- temperature (Float)
- humidity (Float)
- description (String)
- timestamp (DateTime)

## Author
Created as part of DevOps capstone project.
=======
# aniket.bhujbal
Capstone projects for aniket.bhujbal@neuleap.ai
>>>>>>> 123d56f1929164c4e7b7b90c114208af8118dda5
