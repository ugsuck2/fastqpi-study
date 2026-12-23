# FastAPI 
# 화면 view 구성용 템플릿 엔진 -> jinja

# jinja2 패키지


from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates

from pathlib import Path
from datetime import datetime

app = FastAPI()

# templates 폴더 위치: 현재 실행하는 이 파일(app)의 경로 아래 templates 폴더
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

@app.get('/')
def index(request:Request):

    context = {
        "name":"우가영",
        "age":30,
        "price":50000.789,
        "message":"jinja templates",
        "html_text":"<b>bold</b>",
        'fruits':["사과","딸기","포도"],
        "user":{"id":"userid","name":"username"},
        "empty":None,
        "now":datetime.now()
    }
    #return context
    return templates.TemplateResponse(request,"Jinja01.html",context)
    # jinja 문법
    # {{ ... }} 값 출력 (변수,계산식,함수)
    # {% ... %} 문법    (if, for, marco, block)
    # {# ... #} 주석
