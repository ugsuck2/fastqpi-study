
from pydantic import BaseModel, Field

class Member(BaseModel):
    user_id: str = Field(min_length=4, max_length=12)
    age: int = Field(ge=0)
    nickname: str | None = None
    password: str = Field(min_length=8)

from pydantic import BaseModel, Field, field_validator

class Member(BaseModel):
    user_id: str = Field(min_length=4, max_length=12)
    age: int = Field(ge=0)
    nickname: str | None = None
    password: str = Field(min_length=8)

@field_validator('password')
@classmethod

def check_password(cls, v):
    if not any(ch.isdigit() for ch in v):
        raise ValueError('비밀번호에 숫자가 포함되어야 합니다')
    return v

m.model_dump()  m.model_dump_json()

from typing import Annotated
from fastapi import FastAPI, Path, Query

app = FastAPI()

@app.get('/products/{product_id}')
def get_product(product_id: Annotated[int, Path(ge=1, le=1000)],
                min_price: Annotated[int | None, Query(ge=0)] = None) -> dict: #None 이면 실제 값 null
    return {"product_id": product_id, "min_price": min_price}

# product_id = 3인 항목,   product_id = 3이고 최소금액이 1000인 항목,  product_id = 0인 항목
# min_price가 조건을 만족하지 않아 오류 , product_id는 정수형이기때문에 문자열 abc가 와서 오류

from enum import Enum
from typing import Annotated
from fastapi import FastAPI, Query

app = FastAPI()

class Category(str, Enum):
    korean = 'korean'
    western = 'western'

@app.get('/menus/{category}')
def get_menus(category: Category,
              menu_tag: Annotated[list[str], Query(menu_tag='menu-tag')] = []) -> dict:
    return {"category": category, "tags": menu_tag}

@app.post('/cart')
def add_cart(item: Item, quantity: Annotated[int, Body(ge=0)]) -> dict:
    return {"item": item, "quantity": quantity, "total": item.price * quantity}