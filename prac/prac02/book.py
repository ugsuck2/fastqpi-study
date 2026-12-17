from fastapi import APIRouter

book_router = APIRouter()

book_list = [
    {'title':'연민의굴레','price':9000,'janre':'드라마'},
    {'title':'대마법사육성일지','price':8000,'janre':'sf판타지'},
    {'title':'쿠베라','price':10000,'janre':'드라마'}
]

@book_router.get('/books')
def retrieve_books() -> dict:
    return {'books':book_list}

@book_router.post("/books")
def add_book(book:dict) -> dict:   # Todo 객체 기준 검증 in(int) item(str)
    book_list.append(book)
    return {"message":"책 추가 성공"}