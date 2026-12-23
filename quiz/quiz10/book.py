from fastapi import APIRouter,Path,Query,status,HTTPException,Request
from model import Book,BookUpdate,BookOut,BookList,BookStats,OutOfStockError
from typing import Annotated


book_router = APIRouter()
#book_router = APIRouter(prefix="/api",tags=["도서"])

book_list : list[Book] = []


@book_router.post("/books",status_code=status.HTTP_201_CREATED)
def add_book(book:Book) -> dict:   
    for b in book_list:
            if b.id == book.id:   
                raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                            detail="이미 있는 도서입니다")
    book_list.append(book)
    return {"message":"책 추가 성공"}

@book_router.get('/books',response_model=BookList)
def retrieve_book(author : str | None = None) -> dict:
    if author is None:
        return {'books' : book_list}
    return {'books':[b for b in book_list if b.author == author]}



# 나중에 등록하면 /books/search 의 search 가 {book_id} 자리에 먼저 들어가서
# int 변환에 실패하고 422 가 나기 때문이다. (경로는 등록한 순서대로 검사한다)
@book_router.get('/books/search',response_model=BookList)
def search_books(keyword: Annotated[str, Query(min_length=1)]) -> dict:
    result = [b for b in book_list if keyword in b.title]
    return {'books': result}


@book_router.get('/books/stats',response_model=BookStats)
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

@book_router.post('/books/{book_id}/order')
def order_book(book_id: int, quantity: int) -> dict:
    # for book in book_list:
    #     if book.id == book_id:
    #         if book.stock < quantity:
    #             raise OutOfStockError(book.title, book.stock)
    #         book.stock -= quantity
    #         return {"message": "주문 완료", "stock": book.stock}
    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
    #                     detail="해당 id의 책이 없습니다")
    book = find_book(book_id)
    if book.stock < quantity:
        raise OutOfStockError(book.title, book.stock)
    book.stock -= quantity
    return {"message": "주문 완료", "stock": book.stock}

@book_router.get("/books/{book_id}",response_model=BookOut)
def get_book( book_id: Annotated[int, Path(title="book 조회시 식별자 id")]) ->dict:
    
    # for book in book_list:
    #     if book.id == book_id:   
    #         return book
    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
    #                             detail="해당 id의 책이 없습니다")
    return find_book(book_id)


@book_router.put("/books/{book_id}")
def update_book(
    book_data:BookUpdate, book_id:int)->dict:

    # for book in book_list:
    #     if book.id == book_id:
    #         book.title = book_data.title
    #         book.author = book_data.author
    #         book.price = book_data.price
    #         book.stock = book_data.stock
    #         return {"message":"book 정보 수정 성공"}

    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
    #                                 detail="해당 id의 책이 없습니다")
    book = find_book(book_id)
    book.title = book_data.title
    book.author = book_data.author
    book.price = book_data.price
    book.stock = book_data.stock
    return {"message": "book 정보 수정 성공"}


@book_router.delete("/books/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int)-> None:

    # for book in book_list:
    #     if book.id == book_id:
    #         book_list.remove(book)
    #         return
    # raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
    #                                 detail="해당 id의 책이 없습니다")
    book = find_book(book_id)
    book_list.remove(book)

@book_router.delete('/books',status_code=status.HTTP_204_NO_CONTENT)
def delete_all()->None:
    book_list.clear()
    


def find_book(book_id: int) -> Book:
    for book in book_list:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="해당 id의 책이 없습니다")



