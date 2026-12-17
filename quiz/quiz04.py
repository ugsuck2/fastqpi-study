
# 기본세팅
from enum import Enum
from typing import Annotated, Optional


from fastapi import FastAPI, Path, Query


app = FastAPI()


students = [
    {"id": 1, "name": "김민수", "grade": 1, "score": 88},
    {"id": 2, "name": "이영희", "grade": 2, "score": 95},
    {"id": 3, "name": "박철수", "grade": 2, "score": 72},
    {"id": 4, "name": "김민지", "grade": 3, "score": 91},
    {"id": 5, "name": "최지훈", "grade": 1, "score": 65},
]


# 문제1)
@app.get('/students')
def get_students(grade: int | None = None) -> list[dict]:
    if grade is None:                                  
        return students
    return [s for s in students if s['grade'] == grade] 

# 문제2)
@app.get('/students/{student_id}')
def get_students_id(student_id : Annotated[int,Path(title='학생번호',ge=1)] ) -> dict:
    for stu in students:
        if stu['id'] == student_id:
            return stu
    return {"message": "학생이 없습니다"}   

# 문제3)
@app.get('/students/search/name')
def search_stu(keyward= Annotated[str,Query(min_length=2)]) -> dict:
    result = [stu for stu in students if keyward in stu['name']]
    return {'keyward':keyward,'result':result}

# 문제4) 
@app.get('/students/top/{count}')
def count_stu(count: Annotated[int,Path(ge=1)],reverse: bool = False ) -> list[dict]:
    ranked = sorted(students, key=lambda s: s['score'], reverse=not reverse)
    return ranked[:count]


# 문제5)


class Operator(str,Enum):
    add ='add'
    sub ='sub'
    mul ='mul'
    div ='div'

@app.get('/calc/{operator}')
def calc(operator : Operator, a : Annotated[float,Query()], b : Annotated[float,Query()]):
    if operator == Operator.add:
        return a + b
    elif operator == Operator.sub:
        return a - b
    elif operator == Operator.mul:
        return a * b
    elif operator == Operator.div:
        if b == 0:
            return {"message": "0으로 나눌 수 없습니다"}
        return a / b



