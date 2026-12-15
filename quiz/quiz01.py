
from fastapi import FastAPI

from datetime import datetime, date

app = FastAPI()

@app.get('/')
def welcome() -> dict:
    return {'message':'퀴즈1 API 입니다'}

@app.get('/me')
def me() -> dict:
    return {"name": "홍길동", "age": 25, "hobby": ["축구", "게임"]}


menu_list = [{"name": "아메리카노", "price": 4500}, 
            {"name": "라떼", "price": 5000}, 
            {"name": "녹차", "price": 4800}]

@app.get('/menu')
def menu() -> list[dict]:
    return menu_list

@app.get('/menu/cheap')
def menu_cheap() -> list:
    return [item["name"] for item in menu_list if item['price'] < 5000]

@app.get('/today')
def today() -> dict:
    now = datetime.now()
    return {"date": now.strftime("%Y-%m-%d"),"weekday" :"월"}

# 문제 6 
# {"detail":"Not Found"}
# 404 Not Found