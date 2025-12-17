# models.py
from datetime import datetime

from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    """用於 POST 新增與 PUT 完整更新（題目唯一要求：price 必須 > 0）"""

    title: str
    author: str
    publisher: str | None = None
    price: int = Field(..., gt=0)  # 題目唯一明確要求的驗證
    publish_date: str | None = None
    isbn: str | None = None
    cover_url: str | None = None


class BookResponse(BaseModel):
    """API 回傳的書籍格式，包含 id 與 created_at"""

    id: int
    title: str
    author: str
    publisher: str | None
    price: int
    publish_date: str | None
    isbn: str | None
    cover_url: str | None
    created_at: datetime

    class Config:
        from_attributes = True
