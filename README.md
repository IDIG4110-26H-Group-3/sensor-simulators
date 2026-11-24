# Sensor Simulators

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.142-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-supported-2496ED?logo=docker&logoColor=white)

A small [FastAPI](https://fastapi.tiangolo.com/) web service that simulates environmental
sensors. Each endpoint returns a randomized sensor reading, which makes it easy to develop
and test applications (dashboards, IoT backends, alerting systems, …) without any physical
hardware.

## Features

- 🌡️ **Temperature sensor** – random temperature readings
- 🌫️ **Air quality sensor** – random air quality readings
- 📖 **Auto-generated interactive API documentation** (Swagger UI and ReDoc)
- 🐳 **Docker support** – run the whole API with a single command

## API Endpoints

| Method | Endpoint         | Description                                                         | Example response |
| ------ | ---------------- | ------------------------------------------------------------------- | ---------------- |
| GET    | `/`              | Welcome message pointing to the documentation                        | `{"Message": "Check the /docs endpoint to see documentation"}` |
| GET    | `/temperature/`  | Simulated temperature reading – random integer between **15 and 25** (°C) | `21` |
| GET    | `/air_quality/`  | Simulated air quality reading – random integer between **10 and 100** | `87` |
| GET    | `/docs`          | Interactive API documentation (Swagger UI)                          | – |
| GET    | `/redoc`         | Alternative API documentation (ReDoc)                               | – |
| GET    | `/openapi.json`  | Machine-readable OpenAPI schema                                      | – |

> Every request returns a **new random value** – readings are not persisted.
> Requests without a trailing slash (e.g. `/temperature`) are automatically redirected.

### Example requests

```bash
curl http://localhost:8080/temperature/
# 21

curl http://localhost:8080/air_quality/
# 87

curl http://localhost:8080/
# {"Message":"Check the /docs endpoint to see documentation"}
```

## Tech Stack

- [Python 3.14](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/) – web framework
- [Uvicorn](https://www.uvicorn.org/) – ASGI server
- [Docker](https://www.docker.com/) – containerization

## Project Structure

```text
sensor-simulators/
├── README.md
└── simulator/
    ├── main.py               # FastAPI app entry point, mounts all routers
    ├── requirements.txt      # Python dependencies
    ├── Dockerfile            # Docker image definition (python:3.14)
    ├── docker-compose.yml    # Runs the API on port 8080
    └── routers/
        ├── __init__.py
        ├── temperature.py    # GET /temperature/ – temperature sensor
        └── air_quality.py    # GET /air_quality/ – air quality sensor
```

## Getting Started

### Prerequisites

- **Python 3.14** (or any recent Python 3.x) – only needed for local development
- **Docker** (optional) – only if you want to run the service in a container

### Option 1 – Run locally

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate            # Linux/macOS: source venv/bin/activate

# 2. Install the dependencies
pip install -r simulator/requirements.txt

# 3. Start the API
cd simulator
python -m fastapi run main.py --port 8080
```

The API is now available at <http://localhost:8080>.

For development with automatic reload on file changes:

```bash
python -m fastapi dev main.py --port 8080
```

### Option 2 – Run with Docker

```bash
cd simulator
docker compose up --build
```

The API is now available at <http://localhost:8080>.

## Adding a New Sensor

Each sensor lives in its own router module under `simulator/routers/`. To add a new
sensor (e.g. humidity):

1. Create `simulator/routers/humidity.py`:

   ```python
   '''
   Humidity sensor simulator
   '''
   from random import randint
   from fastapi import APIRouter

   router = APIRouter(
       prefix="/humidity",
       tags=["humidity"],
       responses={404: {"description": "Not found"}},
   )

   @router.get("/")
   async def get_humidity():
       '''
       Returns a random value to simulate a humidity sensor
       '''
       return randint(30, 70)
   ```

2. Register the router in `simulator/main.py`:

   ```python
   from .routers import temperature, air_quality, humidity

   app.include_router(temperature.router)
   app.include_router(air_quality.router)
   app.include_router(humidity.router)
   ```

The new endpoint (`GET /humidity/`) and its documentation appear automatically in the
Swagger UI at <http://localhost:8080/docs>.

## Notes

- Readings are plain random integers (`random.randint`) – no real sensor hardware or
  persistence is involved.
- The temperature range (15–25) is intended to represent degrees Celsius; the air quality
  range (10–100) is an abstract index value. Neither carries a unit in the API response.
- The API is unauthenticated and stateless; each request is handled independently.