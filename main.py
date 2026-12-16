from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict

app = FastAPI()

# Q.1 (a)(i): Pydantic model Book with copies >= 0 validation
class Book(BaseModel):
    isbn: str
    title: str
    author: str
    copies: int = Field(..., ge=0)

# In-memory dictionary to store books (key: isbn, value: Book object)
books_db: Dict[str, Book] = {}

# Q.1 (a)(ii): POST /books to add a new book
@app.post("/books", response_model=Book)
def create_book(book: Book):
    if book.isbn in books_db:
        raise HTTPException(status_code=400, detail="Book with this ISBN already exists")
    books_db[book.isbn] = book
    return book

# Q.1 (a)(ii): GET /books to list all books
@app.get("/books")
def get_all_books():
    return list(books_db.values())

# Q.1 (a)(ii): GET /books/{isbn} to fetch a single book
@app.get("/books/{isbn}", response_model=Book)
def get_book_by_isbn(isbn: str):
    if isbn not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    return books_db[isbn]

# Q.1 (b)(i): PATCH /books/{isbn}/borrow to reduce copies by 1
@app.patch("/books/{isbn}/borrow", response_model=Book)
def borrow_book(isbn: str):
    if isbn not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    if books_db[isbn].copies == 0:
        raise HTTPException(status_code=409, detail="No copies available")
    books_db[isbn].copies -= 1
    return books_db[isbn]

# Q.1 (b)(ii): GET /health endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}
