from fastapi import Form,APIRouter,Request,HTTPException
from typing import Annotated
from fastapi.responses import RedirectResponse
from memo_model import Memo
from fastapi.templating import Jinja2Templates
from pathlib import Path



templates = Jinja2Templates(directory=Path(__file__).parent / "/templates")



memo_router = APIRouter()

memos = []

@memo_router.get('/memo')
def get_memo(request: Request, filter: str | None = None):
  if filter == "pinned":
    result = [ memo for memo in memos if memo.pinned ]
  elif filter == "normal":
      result = [ memo for memo in memos if not memo.pinned ]
  else:
      result = memos
  total_count  = len( memos )
  pinned_count = len([ memo for memo in memos if memo.pinned ])
  normal_count = total_count - pinned_count
  return templates.TemplateResponse(request,"my_memo.html",{"memos":result,
                                    "total_count":total_count,"pinned_count":pinned_count,"normal_count":normal_count})

@memo_router.post('/memo/{memo_num}/pinned')
def memo_pinned(memo_num: int):
  for memo in memos:
    if memo.num == memo_num:
      memo.pinned = not memo.pinned
      return RedirectResponse("/memo", status_code=303)
  raise HTTPException(status_code=404,detail="일치하는 번호의 메모없음")

@memo_router.post('/memo/{memo_num}/delete')
def memo_delete(memo_num: int):
  for memo in memos:
      if memo.num == memo_num:
        memos.remove(memo)
        return RedirectResponse("/memo", status_code=303)
  raise HTTPException(status_code=404,detail="일치하는 번호의 메모없음")

@memo_router.post("/memo")
def add_memo(memo: Annotated[Memo, Form()]):
  memo.num = max( (m.num for m in memos), default=0) + 1
  memos.append(memo)
  return RedirectResponse("/memo", status_code=303)