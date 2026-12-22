from fastapi import FastAPI,status,Request
from fastapi.responses  import JSONResponse
from pydantic import BaseModel

app = FastAPI()

class ProductIn(BaseModel):
    name: str
    price: int
    cost: int

class ProductOut(BaseModel):
    name: str
    price: int
product_list = []

@app.post('/products', response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def add_product(product: ProductIn):
    product_list.append(product)
    return product

# 404 : not found 없는id 없는 경로
# 422 : 보낸 값이 모델의 규칙에 맞지 않는다. 필드,타입오류

# response_model : 응답에 보여줄것만 남기는 필터

# class Todo(BaseModel):
#     id: int
#     item: str
#     done: bool = False

# Todo(id=1, item='공부')
# {"id":1,"item":"공부","done":false}
# {"item":"공부","done":false}
# {"id":1,"item":"공부"}

todo_list = []

class Todo(BaseModel):
    id: int
    item: str

# @app.get('/todo/{todo_id}', response_model=Todo)
# def get_todo(todo_id: int):
#     for todo in todo_list:
#         if todo.id == todo_id:
#             return {"todo": todo}
#     return {"message": "일치하는 todo가 없습니다."}

# response_model=Todo는 응답이 {"id": 1, "item": "..."} 모양이길 기대해요.
# 1번은 {"todo": {...}}로 한 겹 감싸서 돌려줬어요. 최상위에 id, item이 없어서 "필드가 없다"며 검사에 실패해요.
# 2번의 {"message": ...}도 Todo 모양이 아니라서 같은 이유로 실패해요.
# 응답을 검사하다가 서버 쪽에서 실패하는 거라서 422가 아니라 500이에요. 틀린 건 클라이언트가 아니라 서버 코드라서요.

todo_list = [Todo(id=1, item='공부')]

#raise HTTPException(status_code=..., detail="...")을 하면 FastAPI가 본문을 항상 {"detail": "..."}로 만들어서 응답


class OutOfStockError(Exception):
    def __init__(self, name: str):
        self.name = name

@app.exception_handler(OutOfStockError)
async def out_of_stock_handler(request: Request, exc: OutOfStockError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error": "OUT_OF_STOCK", "name": exc.name})

@app.get('/stock/{name}')
def get_stock(name: str) -> dict:
    if stock.get(name, 0) <= 0:
        raise OutOfStockError(name)
    return {"name": name, "stock": stock[name]}

# kiwi는 stock에 없어서 get이 기본값 0을 설정

# 처리기를 등록 안 함	->> 500 Internal Server Error (코드에서 처리하지 않은 예외)

# 201은 데코레이터에 status_code=status.HTTP_201_CREATED를 붙였을 때만 나와요. 이 코드에는 없어요.
# 500은 서버 코드가 처리하지 않은 예외가 났을 때예요. 요청 값이 틀린 건 클라이언트 쪽 문제라서 FastAPI가 알아서 422로 응답해요.
# 409는 "이미 있는 것과 충돌"할 때예요. 값이 모델 규칙에 맞지 않는 것과는 달라요.

from fastapi.exceptions import RequestValidationError

@app.exception_handler(RequestValidationError)
def request_validation_handler(request: Request, ex: RequestValidationError):

  errors = []
  for err in ex.errors():
      errors.append({"field": ".".join(str(x) for x in err["loc"]),
                      "message": err["msg"]})
  return JSONResponse(
      status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
      content={"message": "잘못된 요청입니다. 요청값을 확인하세요", "errors": errors})
