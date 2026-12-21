from fastapi import FastAPI
from book import book_router  

app = FastAPI()

app.include_router(book_router,prefix="/api",tags=["도서"])

# prefix로 모든 경로 앞에 /api가 붙고, tags로 /docs에서 '도서' 그룹으로 묶인다

@app.get('/')
def welcome() -> dict:
    return {'message':'book list'}