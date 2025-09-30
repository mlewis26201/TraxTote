from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routes import api, web

app = FastAPI(title="TraxTote Web App", description="A Python web app with API and web interface")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Set up templates
templates = Jinja2Templates(directory="templates")

# Include routers
app.include_router(api.router, prefix="/api", tags=["API"])
app.include_router(web.router, tags=["Web"])

@app.get("/")
async def root():
    return {"message": "Welcome to TraxTote Web App"}