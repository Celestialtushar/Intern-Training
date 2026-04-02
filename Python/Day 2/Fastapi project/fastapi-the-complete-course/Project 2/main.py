from fastapi import FastAPI,Body, Path, Query
from pydantic import BaseModel, Field

app = FastAPI()

class Book:
    id : int
    title : str
    author : str
    description : str
    rating : int
    published_date : int

    def __init__ (self, id, title, author, description, rating, published_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date

class BookRequest(BaseModel):
    id : int = Optional[int] = Field(description='ID is not needed on create', default=None)
    title : str = Field(min_length=3)
    author :str = Field(min_length=1)
    description : str = Field(min_length=1, max_length=100)
    rating : int = Field(gt=-1, lt=6)
    published_date : int = Field(gt=1999, lt=2031)
    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new book",
                "author": "codingwithroby",
                "description": "A new description of a book",
                "rating": 5,
                'published_date': 2029
            }
        }
    }

BOOKS = [
    Book(1, 'Computer Science Pro', 'codingwithroby', 'A very nice book!', 5, 2030),
    Book(2, 'Be Fast with FastAPI', 'codingwithroby', 'A great book!', 5, 2029),
    Book(3, 'Master Endpoints', 'codingwithroby', 'A awesome book!', 5, 2028),
    Book(4, 'HP1', 'Author 1', 'Book Description', 2, 2027),
    Book(5, 'HP2', 'Author 2', 'Book Description', 3, 2026),
    Book(6, 'HP3', 'Author 3', 'Book Description', 1, 2025)
]

@app.get("/books")
async def read_all_books():
    return BOOKS

@app.get("/books/{book_id}")
async def read_books(book_id : int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
        raise HTTPException(status_code=404, detail="Book not found")

@app.get("/books/")
async def read_book_by_rating(rating : int = Query(gt=0, lt=6)):
    books_to_return = []
    for book in books:
        if book.rating ==rating:
            books_to_return.append(book)
    return books_to_return

@app.get("/books/publish/")
async def read_book_by_publish_date(published_date : int = Query(gt=1999, lt=2031)):
    books_to_return = []
    for book in books:
        if book.published_date == published_date:
            books_to_return.append(book)
    return books_to_return

@app.post("/create-book")
async def create_book(book_request : BookRequest):
    new_book =(**book_request.dict())
    BOOKS.append(new_book)

def find_book_id(book: Book):
    if len(BOOKS) > 0:
        return BOOKS[-1].id + 1
    else:
        return 1

    return book
@app.put("/update-book/{book_id}")
async def update_book(book_id : int, book_request : BookRequest):
    book_changed = false
    for i in range(len(BOOKS)):
        id BOOKS[i].id == book_id:
            BOOKS[i] = Book
            bool_changed = true
        raise HTTPException(status_code=404, detail="Book not found")
            
@app.delete("/books/{book_id}")
async def delete_book(book_id : int = Path(gt=0)):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            break
