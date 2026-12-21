from fastapi import APIRouter,Path,Query
from model import Book,BookUpdate
from typing import Annotated

book_router = APIRouter()
#book_router = APIRouter(prefix="/api",tags=["도서"])

book_list : list[Book] = []


@book_router.post("/books")
def add_book(book:Book) -> dict:   
    for b in book_list:
            if b.id == book.id:   
                return {"message":"이미 존재하는 id 입니다."}  
    book_list.append(book)
    return {"message":"책 추가 성공"}

@book_router.get('/books')
def retrieve_book(author : str | None = None) -> dict:
    if author is None:
        return {'books' : book_list}
    return {'books':[b for b in book_list if b.author == author]}



# 나중에 등록하면 /books/search 의 search 가 {book_id} 자리에 먼저 들어가서
# int 변환에 실패하고 422 가 나기 때문이다. (경로는 등록한 순서대로 검사한다)
@book_router.get('/books/search')
def search_books(keyword: Annotated[str, Query(min_length=1)]) -> dict:
    result = [b for b in book_list if keyword in b.title]
    return {'keyword': keyword, 'result': result}


@book_router.get('/books/stats')
def get_books_stats()->dict:
    count = 0
    total_stock = 0
    total_price = 0
    if len(book_list) == 0:
                return {"count":count,"total_stock":total_stock,"avg_price":0}
    for book in book_list:
        count += 1
        total_stock += book.stock
        total_price += book.price
    avg_price = total_price / count
    return {"count":count,"total_stock":total_stock,"avg_price":avg_price}

@book_router.get("/books/{book_id}")
def get_book( book_id: Annotated[int, Path(title="book 조회시 식별자 id")]) ->dict:
    
    for book in book_list:
        if book.id == book_id:   
            return {"book":book}    
    return {"message":"일치하는 책이 없습니다."}


@book_router.put("/books/{book_id}")
def update_book(
    book_data:BookUpdate, book_id:int)->dict:

    for book in book_list:
        if book.id == book_id:
            book.title = book_data.title
            book.author = book_data.author
            book.price = book_data.price
            book.stock = book_data.stock
            return {"message":"book 정보 수정 성공"}

    return {"message":"수정 실패. 존재하지 않는 책 ID 입니다."}


@book_router.delete("/books/{book_id}")
def delete_book(book_id: int)-> dict:

    for book in book_list:
        if book.id == book_id:
            book_list.remove(book)
            return {"message":"삭제되었습니다."}
    return {"message":"삭제 실패. 존재하지 않는 id 입니다."}


@book_router.delete('/books')
def delete_all()->dict:
    book_list.clear()
    return {"message":"전체 삭제 되었습니다."}





