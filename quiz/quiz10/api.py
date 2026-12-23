from fastapi import FastAPI,Request,status
from book import book_router  
from fastapi.responses import JSONResponse
from model import OutOfStockError

app = FastAPI()

app.include_router(book_router,prefix="/api",tags=["도서"])

# prefix로 모든 경로 앞에 /api가 붙고, tags로 /docs에서 '도서' 그룹으로 묶인다

@app.get('/')
def welcome() -> dict:
    return {'message':'book list'}

@app.exception_handler(OutOfStockError)
async def out_of_stock_handler(request: Request, exc: OutOfStockError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error": "OUT_OF_STOCK", "title": exc.title, "stock": exc.stock})
