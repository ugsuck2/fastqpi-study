# 타입힌트
# FastAPI 는 함수에 등록된 "타입 힌트" 를 보고 입력값 검사/변환 수행 , 문서 반영.


print('typehint01.py')

# 1. 타입힌트 : 변수/매개변수/반환값(return) 자료형을 적어두기
# > 파이썬 입장
# 파이썬은 실행할때 타입힌트를 검사하지 않는다
# > FastAPI / pydantic 입장
#   작성한 타입을 기반으로 검증 수행

# name = '나이름'
name: str = '나이름'
age: int = 30
height: float = 179.5
is_student: bool =  True

print(name,age,height,is_student)

age2: int = '스물일곱살'
print(age2)