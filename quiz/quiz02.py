from pydantic import BaseModel,ValidationError, Field, EmailStr, field_validator

from typing import Optional

# 문제 1)
class Book(BaseModel):
    title: str
    author: str
    price: int = Field(ge=0)
    published: int | None = None

boo1 = Book(title='파이썬 코딩 도장', author='남재윤', price=32000) 
print(boo1)
print(boo1.model_dump() )

# 문제 2)
try:
    boo2 = Book(title='FastAPI 웹개발', author='박완서', price=-1000) 
except ValidationError as e :
    print("검증실패 :",e.error_count(),'개')
    for err in e.errors():
        print(' ',err['loc'],err['type'],err['msg'])

# 문제 3)
class OrderItem(BaseModel):
    name: str
    quantity: int = Field(ge=1)
    unit_price: int = Field(gt=0)

class Order(BaseModel):
    order_id: int
    customer: str
    items: list[OrderItem]

my_order = {"order_id": 1, "customer": "홍길동",
            "items": [{"name": "아메리카노", "quantity": 2, "unit_price": 4500},
                        {"name": "케이크", "quantity": 1, "unit_price": 6500}]}

order = Order(**my_order)

print(order)
print(f'총액 {sum(i.quantity * i.unit_price for i in order.items):,}원')

# 문제 4) 
class Member(BaseModel):
    user_id: str = Field(min_length=4,max_length=12)
    email: EmailStr
    age: int

    @field_validator('age')
    @classmethod
    def check_age(cls,value:int) -> int:
        if not (value>=14) :
            raise ValueError('14세 이상만 가입할 수 있습니다.')
        return value

try:
    print(Member(user_id='광석',email='abc.com',age=10))
except ValidationError as e :
    print("검증실패 :",e.error_count(),'개')
    for err in e.errors():
        print(' ',err['loc'],err['type'],err['msg'])

try:
    print(Member(user_id='s2s0ss2',email='abc@naver.com',age=30))
except ValidationError as e :
    print("검증실패 :",e.error_count(),'개')
    for err in e.errors():
        print(' ',err['loc'],err['type'],err['msg'])