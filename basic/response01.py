# response 응답

# 응답 = 상태코드 + 헤더 + 바디

# FastAPI 응답 기본구조 : return 값을 JSON 변환, 상태코드 200, 헤더, content-type: application/json

# 응답코드 확인 -> 개발자도구 Network

from fastapi import FastAPI,status,Response

app = FastAPI()

items = {1:'키보드',2:'마우스'}

@app.get('/items')
def get_items() -> dict:
    return {'items':items}

# 2. 응답에 대한 상태코드 지정   status_code =

# 404 200 X
# status 상수 코드
@app.post('/items',status_code= status.HTTP_201_CREATED)
def add_item(name:str)->dict:
    new_id = max(items) + 1
    items[new_id] = name
    return {"message":"추가완료","id":new_id}


@app.delete('/items/{item_id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id:int):
    items.pop(item_id,None)
    #return {"message":"삭제성공"}      리턴 없이도 가능 NO_CONTENT 니깐


# 3. Response 객체 활용 : 헤더, 쿠키, 상태코드 설정
@app.get('/header')
def with_header(response:Response)->dict:
    response.headers["X-Message"] = "hello"         #사용자 정의한 커스텀 헤더
    response.set_cookie(key="visited",value="yes")  #쿠키
    return {"message":"Cookie Header 응답"}

@app.get('/check/{item_id}')
def check(item_id:int,response:Response) -> dict:
    if item_id not in items: # 찾는게 없으면 404 로 응답
        response.status_code = status.HTTP_404_NOT_FOUND
        return {"message":"해당 id 아이템 없음"}
    
    return {"item":items[item_id]}


# 4. 응답 클래스 단위로 직접 반환
