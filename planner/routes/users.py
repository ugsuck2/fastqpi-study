
from fastapi import APIRouter, HTTPException, status, Depends,Request,Form
from models.users import User,UserSignIn,UserCreate,UserOut,UserStat
from database.connection import get_session
from typing import Annotated
from sqlmodel import Session
from repositories import users as user_repository
from repositories import events as event_repository
from models.events import Event
from fastapi.responses import RedirectResponse

from auth.hash_password import HashPassword
from auth.session import login_user,logout_user,get_login_user,LoginUserDep,RequiredUserDep

from routes.templating import templates

user_router = APIRouter()

hass_password = HashPassword()

# user_router = APIRouter(prefix="/user",tags=["User"])

SessionDep = Annotated[Session, Depends(get_session)]

def redirect(url: str) -> RedirectResponse:
    return RedirectResponse(url,status_code=status.HTTP_303_SEE_OTHER)


@user_router.get('/signup')
def signup_form(request: Request):
    return templates.TemplateResponse(request,"users/signup.html")

@user_router.get("/")
def get_users(session: SessionDep) -> list[UserOut]:
    return user_repository.get_users(session)

# @user_router.post('/signup', status_code=status.HTTP_201_CREATED)
# def signup_new_user(data: UserCreate, session: SessionDep) -> dict:

#     # 동일 사용자가 존재하면 중복X DB email로 조회
#     user_exist = user_repository.get_user_by_email(session, data.email)
#     if user_exist:
#         raise HTTPException(status_code=status.HTTP_409_CONFLICT,
#                             detail="이미 가입된 이메일 입니다.")

#     # 중복 없으면 가입 진행 (저장)
#     #user = user_repository.create_user(session,data.email, data.password)
#     user = user_repository.create_user(session,data.email,
#                                         hass_password.create_hash(data.password)) # 비밀번호 암호화
#     # 가입된 user 정보 


#     # PRG Post Redirect Get
    
#     #return {"message":"가입 성공"}
#     #return RedirectResponse("/user/login", status_code=status.HTTP_303_SEE_OTHER)
#     return redirect("/user/login")

@user_router.post('/signup')
def signup_new_user(request: Request, data: Annotated[UserCreate, Form()], session: SessionDep):

    user_exist = user_repository.get_user_by_email(session, data.email)
    if user_exist:
        return templates.TemplateResponse(request, "users/signup.html",
                                        context={"email": data.email, "error": "존재하는 아이디입니다."},
                                        status_code=status.HTTP_409_CONFLICT)

    user_repository.create_user(session, data.email,
                                hass_password.create_hash(data.password))  # 암호화해서 저장
    return redirect("/user/login")

@user_router.get("/login")
def login_form(request: Request):
    return templates.TemplateResponse(request, "users/login.html")


@user_router.post("/signin")
def login(request: Request, session: SessionDep,
        user: Annotated[UserSignIn, Form()]):
    # 이메일 존재여부
    user_exist = user_repository.get_user_by_email(session, user.email)
    if user_exist is None :
        return templates.TemplateResponse(request, "users/login.html",
                                        context={"email":user.email,"error":"이메일 또는 비밀번호가 틀렸습니다. 잘못된 로그인 정보입니다."})
    # user_exist.password 암호화된 비밀번호
    # user.password 사용자가 입력한 평문 비밀번호
    is_success = hass_password.verify_hash(user.password, user_exist.password)
    if not is_success:
        return templates.TemplateResponse(request, "users/login.html",
                                            context={"email":user.email,"error":"이메일 또는 비밀번호가 틀렸습니다. 잘못된 로그인 정보입니다."})
    # 로그인 성공
    # 세션 영역에 로그인한 사용자의 정보를 저장

    login_user(request,user_exist)
    return redirect("/user/mypage")


# #로그인 api 처리방식
# @user_router.post("/signin")
# def signin_user(user: UserSignIn,  session: SessionDep, data:UserCreate) -> dict:
#     # 이메일 존재여부
#     user_exist = user_repository.get_user_by_email(session, data.email)
#     if user_exist is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                                     detail="존재하지 않는 사용자입니다.")

#     # 비밀번호 일치 여부
#     # db역할  users -> User -> password    ==   요청정보 user  ->  password
#     if user_exist.password != user.password:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
#                                     detail="잘못된 로그인 정보입니다.")

#     return {"message":"로그인 성공"}


# 회원가입처리 및 화면 응답 형태
@user_router.post('/signup')
def signup_new_user(request:Request ,data: Annotated[UserCreate,Form()], session: SessionDep):

    #data.email
    #data.password


    # 동일 사용자가 존재하면 중복X DB email로 조회
    user_exist = user_repository.get_user_by_email(session, data.email)
    if user_exist:
        return templates.TemplateResponse(request, "users/signup.html", 
                                        context={"email":data.email,"error":"존재하는 아이디입니다."},
                                        status_code=status.HTTP_409_CONFLICT)
    # 중복 없으면 가입 진행 (저장)
    user = user_repository.create_user(session,data.email, data.password)

    # 가입된 user 정보 

    return {"message":"가입 성공"}



@user_router.get("/stats")
def user_stats(session: SessionDep) -> list[UserStat]:
    return user_repository.get_user_stats(session)

@user_router.get('/mypage')
#def mypage(request: Request, session:SessionDep, user:LoginUserDep):  # user 정보를 획득하는 단계 까지만
def mypage(request: Request, session:SessionDep, user:RequiredUserDep):
    # print(request.session["email"])
    # print(request.session["user_id"])

    # user_id = request.session.get("user_id")
    # if user_id is None:
    #     return redirect("/user/login")

    # user = user_repository.get_user(session,request.session["user_id"])


    #RequiredUserDep 내부에서 user찾기, 없으면 raise Exception 처리가 포함되어있어서...

    # user = get_login_user(request, session)
    # if user is None:
    #     return redirect("/user/login")

    events = event_repository.get_events_by_creator(session,request.session["user_id"])

    return templates.TemplateResponse(request,"users/mypage.html",
                                    context={"user":user,"events":events})

@user_router.post("/logout")
def logout(request:Request):
    logout_user(request)
    return redirect("/user/login")



@user_router.get('/{user_id}/events')
def get_user_events(session: SessionDep, user_id: int) -> list[Event]:

    if user_repository.get_user(session,user_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                            detail="존재하지 않는 사용자입니다.")
    event_list = event_repository.get_events_by_creator(session,user_id)
    return event_list

