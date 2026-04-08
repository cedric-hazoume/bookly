from fastapi import FastAPI, status
from fastapi.exceptions import HTTPException
from typing import Optional, List
from pydantic import BaseModel


app = FastAPI()

books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "publisher": "Scribner", "publish_date": "1925-04-10", "page_count": 218, "language": "English"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee", "publisher": "J.B. Lippincott & Co.", "publish_date": "1960-07-11", "page_count": 281, "language": "English"},
    {"id": 3, "title": "1984", "author": "George Orwell", "publisher": "Secker & Warburg", "publish_date": "1949-06-08", "page_count": 328, "language": "English"},
    {"id": 4, "title": "Pride and Prejudice", "author": "Jane Austen", "publisher": "T. Egerton", "publish_date": "1813-01-28", "page_count": 432, "language": "English"},
    {"id": 5, "title": "The Catcher in the Rye", "author": "J.D. Salinger", "publisher": "Little, Brown and Company", "publish_date": "1951-07-16", "page_count": 277, "language": "English"}
]

class Book(BaseModel):
  id: int
  title: str
  author: str
  publisher: str
  publish_date: str
  page_count: int
  language: str


class BookUpdateModel(BaseModel):
  title: str
  author: str
  publisher: str
  page_count: int
  language: str



@app.get("/books", response_model=List[Book])
async def get_all_books():
  return books


@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_book(book_data: Book) -> dict:
  new_book = book_data.model_dump()

  books.append(new_book)
  return {"message": "Book created successfully", "book": new_book}


@app.get("/book/{book_id}")
async def get_book(book_id: int) -> dict:
  for book in books:
    if book["id"] == book_id:
      return book
  raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND, 
    detail="Book not found"
  )


@app.patch("/book/{book_id}")
async def update_book(book_id: int, book_update_data: BookUpdateModel) -> dict:
  for book in books:
    if book["id"] == book_id:
      book.update(book_update_data.model_dump())
      return {"message": "Book updated successfully", "book": book}
  raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND, 
    detail="Book not found"
  )


@app.delete("/book/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int):
  for index, book in enumerate(books):
    if book["id"] == book_id:
      del books[index]
      return {"message": "Book deleted successfully"}
  raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND, 
    detail="Book not found"
  )