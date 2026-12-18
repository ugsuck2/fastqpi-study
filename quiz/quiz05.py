from enum import Enum
from typing import Annotated

from fastapi import FastAPI, Path, Query

app = FastAPI()

scores = {
1: {"kor": 90, "eng": 85, "math": 95},
2: {"kor": 70, "eng": 100, "math": 80},
}


# 문제 1

class Subject(Enum):
    kor = 'kor'
    eng = 'eng'
    math = 'math'

@app.get('/students/{student_id}/scores/{subject}')
def get_stu_id_score(student_id: Annotated[int,Path(ge=1,le=100)]
                    ,subject: Subject) -> dict:
    if student_id not in scores:
        return {"message": "학생이 없습니다"}
    score = scores[student_id][subject.value]
    return {"student_id":student_id , "subject":subject.value,"score":score}


# 문제 2
products = ["사과", "바나나", "포도", "귤", "배", "딸기", "수박"]

@app.get('/products')
def get_products(skip: Annotated[int,Query(ge=0)] = 0,
                limit:Annotated[int,Query(ge=1,le=10)]=3) -> dict:
    total = len(products)
    items = products[skip:skip+limit]
    return {'total' : total, 'items' : items}

# 문제 3
books = [
{"title": "파이썬 코딩 도장", "price": 32000},
{"title": "혼자 공부하는 파이썬", "price": 22000},
{"title": "FastAPI 웹 개발", "price": 30000},
{"title": "자바의 정석", "price": 36000},
]

@app.get('/books')
def get_books(keyword: Annotated[str | None,Query()] = None, 
            min_price : Annotated[int | None,Query(ge=0)] = None,
            max_price : Annotated[int | None,Query(ge=0)] = None) -> dict:

    if min_price is not None and max_price is not None and min_price > max_price:
        return {"message": "가격 범위가 잘못되었습니다"}
    
    result = books
    if keyword is not None:
        result = [b for b in result if keyword in b['title']]
    if min_price is not None:
        result = [b for b in result if b['price'] >= min_price]
    if max_price is not None:
        result = [b for b in result if b['price'] <= max_price]

    return {"total": len(result), "books": result}  


# 문제 4) 

menus = [
{"name": "김치찌개", "tags": ["매운", "국물"]},
{"name": "떡볶이", "tags": ["매운", "분식"]},
{"name": "된장찌개", "tags": ["국물"]},
{"name": "냉면", "tags": ["차가운", "면"]},
]


@app.get('/menus')
def get_menus(menu_tag: Annotated[list[str],Query(alias='menu-tag')] = []) -> list[str]:
    result = [menu['name'] for menu in menus if all(tag in menu['tags'] for tag in menu_tag)]
    return result

