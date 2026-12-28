
from fastapi import APIRouter, HTTPException, status
from models.users import User,UserSignIn,UserOut
from models.events import Event


user_router = APIRouter()

# user_router = APIRouter(prefix="/user",tags=["User"])

users = {}      # {email:User}

@user_router.get('/')
def get_users() -> list[UserOut]:
    return list(users.values)

@user_router.post('/signup')
def signup_new_user(data: User)-> dict:

    # 동일 사용자가 존재하면 중복X
    if data.email in users:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 가입된 이메일 입니다.")
    users[data.email] = data    # email(key) = User(data)

    return {"message":"가입 성공"}


@user_router.post("/signin")
def signin_user(user: UserSignIn) -> dict:
    # 이메일 존재여부
    if user.email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                    detail="존재하지 않는 사용자입니다.")

    # 비밀번호 일치 여부
    # db역할  users -> User -> password    ==   요청정보 user  ->  password
    if users[user.email].password != user.password:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                                    detail="잘못된 로그인 정보입니다.")

    return {"message":"로그인 성공"}

@user_router.get('/{email}/events')
def get_user_events(email: str) -> list[Event]:
    if email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="회원이 존재하지 않습니다")
    return users[email].events

