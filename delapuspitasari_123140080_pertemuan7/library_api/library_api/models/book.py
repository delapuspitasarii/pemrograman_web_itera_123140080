from sqlalchemy import Column, String, Integer, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Book(BaseModel):
    """Model buku yang berelasi ke Category via category_id."""
    __tablename__ = 'books'

    title = Column(String(150), nullable=False, index=True)
    author = Column(String(100), nullable=False)
    isbn = Column(String(30), unique=True, nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    summary = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)

    # Foreign Key ke tabel categories
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)

    # Relasi Many-to-One kembali ke Category
    category = relationship('Category', back_populates='books')

    def __repr__(self):
        return f"<Book(title='{self.title}', isbn='{self.isbn}')>"