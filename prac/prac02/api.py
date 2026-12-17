from fastapi import FastAPI
from book import book_router  

app = FastAPI()

app.include_router(book_router,prefix="/api",tags=["book"])

@app.get('/')
def welcome() -> dict:
    return {'message':'book app'}