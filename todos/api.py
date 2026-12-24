
# 간단한 todo API

# 실행 todos 폴더로 이동해서 서버 실행
# 해당 폴더 경로를 시작점 기준으로 다른 모듈을 import 실행
# cd todos
# uvicorn api:app --reload

from fastapi import FastAPI
from todo import todo_router        #todos 폴더기준 실행 -> 동일경로에 todo.py
from pathlib import Path
from fastapi.staticfiles import StaticFiles

# api.py : FastAPI 앱 생성 + 경ㅀ별 라우터를 등록하는 시작파일

# todo.py : todo 관련 라우트 파일
# xxx.py
# zzz.py

app = FastAPI()

app.include_router(todo_router)  # todo 라우터를 등록

#app.include_router(todo_router,prefix="/api",tags=["todo"])
# 127.0.0.1:8000/api/todo


# fastapi app 에 static (정적) 파일 연결 설정
# xxxxx.8000/api/todo
# view 템플릿 상에서 접근 url_for("static")

# list dict
# db 대용으로 변수로 활용
todo_list = [
    {'id':1,'item':'환경구축'},
    {'id':2,'item':'todos api 생성'}
]

@app.get('/')
def welcome() -> dict:
    return {'message':'todo app'}

app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
