# main.py
from fastapi import FastAPI, HTTPException, Path, Query

import database as db
from models import BookCreate, BookResponse

app = FastAPI(title="博客來 AI 書籍管理 API")


@app.get("/")
def root():
    """API 根路徑，回傳歡迎訊息"""
    return {"message": "AI Books API"}


@app.get("/books", response_model=list[BookResponse])
def get_books(
    skip: int = Query(0, ge=0, description="跳過筆數"),
    limit: int = Query(10, ge=1, le=100, description="每頁筆數"),
):
    """分頁取得所有書籍"""
    return db.get_all_books(skip, limit)


@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int = Path(..., gt=0, description="書籍 ID")):
    """根據 ID 取得單一書籍，若不存在回傳 404"""
    book = db.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.post("/books", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate):
    """新增一本書，回傳 201 與完整資料"""
    book_id = db.create_book(
        title=book.title,
        author=book.author,
        publisher=book.publisher,
        price=book.price,
        publish_date=book.publish_date,
        isbn=book.isbn,
        cover_url=book.cover_url,
    )
    return db.get_book_by_id(book_id)


@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book: BookCreate, book_id: int = Path(..., gt=0)):
    """完整更新指定 ID 的書籍，若不存在回傳 404"""
    if not db.get_book_by_id(book_id):
        raise HTTPException(status_code=404, detail="Book not found")

    db.update_book(
        book_id=book_id,
        title=book.title,
        author=book.author,
        publisher=book.publisher,
        price=book.price,
        publish_date=book.publish_date,
        isbn=book.isbn,
        cover_url=book.cover_url,
    )
    return db.get_book_by_id(book_id)


@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int = Path(..., gt=0)):
    """刪除指定 ID 的書籍，若不存在回傳 404"""
    if not db.get_book_by_id(book_id):
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete_book(book_id)
