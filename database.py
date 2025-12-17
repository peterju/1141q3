# database.py
import sqlite3

DATABASE_NAME = "bokelai.db"


def get_db_connection() -> sqlite3.Connection:
    """建立並回傳 SQLite 連線，已設定 row_factory"""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def get_all_books(skip: int, limit: int) -> list[dict]:
    """取得分頁書籍列表，按 ID 降冪排列"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM books ORDER BY id DESC LIMIT ? OFFSET ?", (limit, skip))
    rows = cur.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_book_by_id(book_id: int) -> dict | None:
    """根據 ID 取得單本書籍，不存在回傳 None"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def create_book(
    title: str,
    author: str,
    publisher: str | None,
    price: int,
    publish_date: str | None,
    isbn: str | None,
    cover_url: str | None,
) -> int:
    """新增一本書，回傳新建立的 ID"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO books
           (title, author, publisher, price, publish_date, isbn, cover_url)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (title, author, publisher, price, publish_date, isbn, cover_url),
    )
    conn.commit()
    book_id = cur.lastrowid or 0
    conn.close()
    return book_id


def update_book(
    book_id: int,
    title: str,
    author: str,
    publisher: str | None,
    price: int,
    publish_date: str | None,
    isbn: str | None,
    cover_url: str | None,
) -> bool:
    """完整更新一本書，回傳是否成功"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        """UPDATE books SET
           title=?, author=?, publisher=?, price=?,
           publish_date=?, isbn=?, cover_url=?
           WHERE id=?""",
        (title, author, publisher, price, publish_date, isbn, cover_url, book_id),
    )
    conn.commit()
    success = cur.rowcount > 0
    conn.close()
    return success


def delete_book(book_id: int) -> bool:
    """刪除指定 ID 的書籍，回傳是否成功"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    success = cur.rowcount > 0
    conn.close()
    return success
