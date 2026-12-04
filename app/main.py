from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse # to return HTML responses for the home page
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates # to load html/css/js files from the templates and static folders
from app.api.routes import router # the router we created in the routes.py file to handle the API endpoints
from app.core.config import get_settings, BASE_DIR
from app.core.logging import configure_logging # to quickly configure logging for the application, which will help in debugging and monitoring the application
from app.services.audit import init_db


configure_logging() # initializing the logging configuration for the application, which will help in debugging and monitoring the application
settings = get_settings()
init_db()


app = FastAPI(title=settings.app_name, version="1.0.0")

app.include_router(router)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# default route to serve the home page of the application. It will render the index.html file from the templates folder and pass the request and 
# app_name to the template for rendering.
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "app_name": settings.app_name})