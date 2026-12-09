from sqlalchemy import Column, String, Text, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel


class Category(BaseModel):
    """Model kategori buku (One-to-Many ke Book)."""
    __tablename__ = 'categories'

    name = Column(String(100), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)

    # Relasi One-to-Many dengan model Book
    books = relationship('Book', back_populates='category')

    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"