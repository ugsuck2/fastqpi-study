
from fastapi import APIRouter, HTTPException, status, Depends
from models.users import User,UserSignIn,UserCreate,UserOut,UserStat
from database.connection import get_session
from typing import Annotated
from sqlmodel import Session
from repositories import users as user_repository
from repositories import events as event_repository
from models.events import Event

user_router = APIRouter()

# user_router = APIRouter(prefix="/user",tags=["User"])

SessionDep = Annotated[Session, Depends(get_session)]

@user_router.get("/")
def get_users(session: SessionDep) -> list[UserOut]:
    return user_repository.get_users(session)

@user_router.post('/signup', status_code=status.HTTP_201_CREATED)
def signup_new_user(data: UserCreate, session: SessionDep) -> dict:

    # 동일 사용자가 존재하면 중복X DB email로 조회
    user_exist = user_repository.get_user_by_email(session, data.email)
    if user_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 가입된 이메일 입니다.")

    # 중복 없으면 가입 진행 (저장)
    user = user_repository.create_user(session,data.email, data.password)

    # 가입된 user 정보 

    return {"message":"가입 성공"}


@user_router.post("/signin")
def signin_user(user: UserSignIn,  session: SessionDep, data:UserCreate) -> dict:
    # 이메일 존재여부
    user_exist = user_repository.get_user_by_email(session, data.email)
    if user_exist is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                    detail="존재하지 않는 사용자입니다.")

    # 비밀번호 일치 여부
    # db역할  users -> User -> password    ==   요청정보 user  ->  password
    if user_exist.password != user.password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                    detail="잘못된 로그인 정보입니다.")

    return {"message":"로그인 성공"}


@user_router.get("/stats")
def user_stats(session: SessionDep) -> list[UserStat]:
    return user_repository.get_user_stats(session)


@user_router.get('/{user_id}/events')
def get_user_events(session: SessionDep, user_id: int) -> list[Event]:

    if user_repository.get_user(session,user_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                            detail="존재하지 않는 사용자입니다.")
    event_list = event_repository.get_events_by_creator(session,user_id)
    return event_list