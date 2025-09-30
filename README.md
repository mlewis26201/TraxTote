# TraxTote Web App

A Python-based web application with API interface and traditional web interface, containerized with Docker.

## Features

- FastAPI framework for both API and web serving
- RESTful API endpoints
- Web interface with HTML templates
- Static file serving
- Docker containerization

## Local Development

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

3. Open your browser to `http://localhost:8000` for API root, or `http://localhost:8000/home` for web interface.

## Docker

1. Build the image:
   ```
   docker build -t trax tote .
   ```

2. Run the container:
   ```
   docker run -p 8000:8000 trax tote
   ```

## API Endpoints

- `GET /api/items` - Get all items
- `POST /api/items` - Create a new item

## Web Routes

- `GET /home` - Home page