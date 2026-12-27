from fastapi import Request,APIRouter
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path as FilePath

templates = Jinja2Templates(directory=FilePath(__file__).parent / "templates")

kitchen_router = APIRouter()

@kitchen_router.get("/temperature")
def get_temperature(request: Request):
    return templates.TemplateResponse(request, "temperature.html", {"온도": 주방.냉장고.온도})

@kitchen_router.post("/temperature/up")
def temp_up():
    주방.냉장고.온도올리기()
    return RedirectResponse("/temperature", status_code=303)

@kitchen_router.post("/temperature/down")
def temp_down():
    주방.냉장고.온도내리기()
    return RedirectResponse("/temperature", status_code=303)