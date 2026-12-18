from typing import Optional


from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

class Todo(BaseModel):
    id: int
    item: str
    done : bool = False


todo_router = APIRouter()
todo_list: list[Todo] = []

app = FastAPI()
app.include_router(todo_router)

@app.post('/todo')
def post_todo(todo:Todo) ->dict:
    for todo_i in todo_list:
        if todo_i.id == todo.id:
            return {"message":"Todo with supplied ID already exists."}
    todo_list.append(todo)
    return {"message":"todo 추가 완료!"}

@app.get('/todo')
def retrieve_todos(done: bool | None = None)->dict:
    if done is None:
        return {'todos': todo_list}
    return {'todos': [t for t in todo_list if t.done == done]}

@app.get('/todo/{todo_id}')
def get_todo(todo_id:int,done:bool | None = None)->dict:
    for todo in todo_list:
        if todo.id == todo_id:   
            if done is None or todo.done == done:
                return {"todo":todo}   
    return {"message":"일치하는 todo가 없습니다."}

@app.patch('/todo/{todo_id}/done')
def patch_todo(todo_id:int)->dict:
    for todo in todo_list:
        if todo.id == todo_id:
            todo.done = not todo.done
            return {"message": "Todo status changed.", "todo": todo}
    return {"message": "일치하는 todo가 없습니다."}   

class TodoCreate(BaseModel):
    item: str

@app.post('/todo/auto')
def auto_post(todo:TodoCreate)->dict:
    if not todo_list:
        new_id = 1
    else:
        new_id = max(t.id for t in todo_list) + 1
    new_todo = Todo(id=new_id,item=todo.item)
    todo_list.append(new_todo)
    return {"todo":new_todo}
