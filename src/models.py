from dataclasses import dataclass
from typing import Set, Optional
from datetime import date
@dataclass
class Book:
    book_id: str
    title: str
    author: str
    available: bool = True

    def borrow(self):
        if not self.available:
            raise ValueError("Book is not available")
        self.available = False

    def return_book(self):
        self.available = True
@dataclass
class Member:
    member_id: str
    name: str
    borrowed_books: Set[str]

    def borrow_book(self, book_id):
        if len(self.borrowed_books) >= 3:
            raise ValueError("Borrow limit reached")
        self.borrowed_books.add(book_id)

    def return_book(self, book_id):
        if book_id not in self.borrowed_books:
            raise ValueError("Book not borrowed")
        self.borrowed_books.remove(book_id)
@dataclass
class BorrowRecord:
    member_id: str
    book_id: str
    borrow_date: date
    return_date: Optional[date] = None