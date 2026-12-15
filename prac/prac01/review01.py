from fastapi import FastAPI

app = FastAPI()

book_list = [
    {"title": "FastAPI 입문", "price": 25000},
    {"title": "파이썬 기초", "price": 18000},
    {"title": "SQL 첫걸음", "price": 22000},
    {"title": "HTML 기초", "price": 15000},
]

@app.get('/')
def welcome() -> dict:
    return {'message':"복습 API 입니다"}

@app.get('/book')
def book() -> list:
    return book_list

@app.get('/books/cheap')
def book() -> list[str]:
    return [book['title'] for book in book_list if book['price']<20000]