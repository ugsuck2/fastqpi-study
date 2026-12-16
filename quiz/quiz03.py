from pydantic import BaseModel,ValidationError, Field, EmailStr, field_validator

# 문제 1)

class Product(BaseModel):
    name: str
    price: int = Field(gt=0)
    stock: int = Field(default=0,ge=0)
    tags: list[str] = Field(default_factory=list)

product_data = {"name": "무선 마우스", "price": 25000}

user_data = Product.model_validate(product_data)

print(user_data.model_dump())

# 문제 2)

class Member(BaseModel):
    id: int
    nickname: str
    point: int | None = None

cases = [
{"id": "7", "nickname": "kim"}, 
# 1) 예측 : 성공 {"id": "7", "nickname": "kim","point":None}
{"id": 7.5, "nickname": "kim"},
# 2) 예측 : 실패 id가 정수형인데 실수형값을 넣음
{"id": 7, "nickname": 123},
# 3) 예측 실패 닉네임이 문자열인데 정수형을 넣음:
{"id": 7, "nickname": "kim", "point": None}, 
# 4) 예측 : 성공 {"id": 7, "nickname": "kim", "point": None}
{"id": 7, "nickname": "kim", "age": 20}, 
# 5) 예측 : 실패, age란 걸 지정하지 않음
# 선언하지 않은 값은 조용히 무시된다 -> 성공
]

for i, data in enumerate(cases, 1):
    try:
        print(i, Member(**data))
    except ValidationError as e:
        print(i, "실패 :", e.errors()[0]["msg"])

# 문제3

bad_member = {"id": "abc"}

try:
    print(Member(**bad_member))
    #Member.model_validate(bad_member)
except ValidationError as e :
    print("검증실패 :",e.error_count(),'개')
    for err in e.errors():
        print(' ',err['loc'],err['type'],err['msg'])


# 문제 4