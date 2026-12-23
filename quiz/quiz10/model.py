
from pydantic import BaseModel, Field


class Book(BaseModel):
    id : int
    title : str
    author : str
    price : int = Field(ge=0)
    stock : int = 0
    model_config = {
        "json_schema_extra": {
            "example": {"id": 1, "title": "파이썬 코딩 도장", "author": "남재윤",
                        "price": 32000, "stock": 5}
        }
    }

class BookUpdate(BaseModel):
    title : str
    author :str
    price : int
    stock : int
    model_config = {
            "json_schema_extra":{
                "example":[
                    {"title": "수정할 제목", "author": "수정할 저자",
                        "price": 30000, "stock": 3}
                ]
            }
        }

class BookOut(BaseModel):
    id: int
    title: str
    author: str
    price: int

class BookList(BaseModel):
    books: list[BookOut]

class BookStats(BaseModel):
    count: int
    total_stock: int
    avg_price: float

class OutOfStockError(Exception):
    def __init__(self, title: str, stock: int):
        self.title = title
        self.stock = stock
