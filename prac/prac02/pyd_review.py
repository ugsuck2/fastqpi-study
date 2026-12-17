from pydantic import BaseModel,Field,ValidationError,field_validator

class Book(BaseModel):
    title : str
    price : int
    janre : str | None = None
    tags  : list[str] = Field(default_factory=list)

my_book = Book(title='연민의굴레', price='9000')

print(my_book)
print(type(my_book.price))

try:
    my_book2 = Book(title='쿠베라')
except ValidationError as e:
    print("검증실패 : ", e.error_count(), '개')
    
    for err in e.errors():
        #print(' ', err['loc'], err['type'], err['msg'])
        print( err['loc'], err['type'],err['msg'])

data = {"title": "대마법사육성일지", "price": 8000}


my_book3 = Book.model_validate(data)
print(my_book3.model_dump(exclude_unset=True))


