@router.get("/temperature")
def get_temperature(request: Request):
    return templates.TemplateResponse(request, "temperature.html", {"온도": 주방.냉장고.온도})

@router.post("/temperature/up")
def temp_up():
    주방.냉장고.온도올리기()
    return RedirectResponse("/temperature", status_code=303)