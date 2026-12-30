
import json
from sqlmodel import Session, text
from models.users import User,UserCreate

USER_COLUMNS = " id, email, password "


def get_user_by_email(session: Session, email:str) -> User | None:

    row = session.exec(text(f" select {USER_COLUMNS} from users where email = :email"),
                params={"email":email}).mappings().first()
    
    return User.model_validate(row) if row else None

def get_user(session:Session, user_id:int) -> User | None:

    row = session.exec(text( f" select {USER_COLUMNS} from users where id = :user_id"),
                    params={"user_id":user_id}).mappings().first()

    return User.model_validate(row) if row else None


#def create_user(session:Session, user:UserCreate):
def create_user(session:Session, email: str, password: str) -> User:
    row = session.exec(text(f"insert into users (email,password) values (:email, :password) returning {USER_COLUMNS}"),
                params={"email":email,"password":password}).mappings().first
    session.commit()
    user = User.model_validate(row)
    return user