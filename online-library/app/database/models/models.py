from sqlalchemy.orm import (
    declarative_base,
    Mapped,
    mapped_column
)

from sqlalchemy import BigInteger, Integer
from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    login: Mapped[str]
    password: Mapped[str]
    name: Mapped[str]

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    name: Mapped[str]
    author: Mapped[str]
    img: Mapped[str]
    year: Mapped[int]

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "author": self.author,
            "year": self.year,
            "img": self.img,
        }
    
class Favourite(Base):
    __tablename__ = 'favourites'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))  # Предполагается, что есть модель User
    book_id = Column(Integer, ForeignKey('books.id'))

    book = relationship("Book", back_populates="favourites")

    # Обратная связь в модели Book
    Book.favourites = relationship("Favourite", back_populates="book")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "author": self.author,
            "year": self.year,
            "img": self.img,
        }  

