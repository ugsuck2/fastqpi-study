from fastapi import  FastAPI,Path,status,HTTPException
from pydantic import BaseModel
from typing import Annotated
from fastapi.responses import JSONResponse

class UserIn(BaseModel):
    username: str
    password: str
    email: str
    nickname: str | None = None

class UserOut(BaseModel):
    username: str
    email: str
    nickname: str | None = None

class UserList(BaseModel):
    users: list[UserOut]

class UserSummary(BaseModel):
    username: str
    email_domain: str

app = FastAPI()




user_list:list[UserIn] = [
    UserIn(username='광석',password='s2s0ss2',
        email='s2s0ss2@naver.com',nickname='s2')
]

@app.post('/users',response_model=UserOut,status_code=status.HTTP_201_CREATED)
def user_post(user: UserIn):
    user_list.append(user)
    return user


@app.get('/users',response_model=UserList)
def retrieve_users()->dict:
    return {'users':user_list}


@app.get('/users/{username}',response_model=UserOut,response_model_exclude_unset=True)
def get_user( username: Annotated[str,Path(title="user 조회시 식별자 username")]):
    for user in user_list:
        if user.username == username:
            return user.model_dump(exclude_unset=True)
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND,
                        content={"message": "일치하는 user가 없습니다."})

@app.get('/users/{username}/summary')
def get_summary(username: str) ->UserSummary:
    for user in user_list:
        if user.username == username:
            return UserSummary(username=user.username,
                            email_domain=user.email.split('@')[1])
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='일치하는 user가 없습니다.')


