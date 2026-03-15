from typing import Dict, List
from datetime import date
from .models import Book, Member, BorrowRecord
class Library:

    def __init__(self):
        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self.records: List[BorrowRecord] = []
    def add_book(self, book_id: str, title: str, author: str):
        if book_id in self.books:
            raise ValueError("Book ID already exists")

        book = Book(book_id, title, author)
        self.books[book_id] = book
    def add_member(self, member_id: str, name: str):
        if member_id in self.members:
            raise ValueError("Member already exists")

        member = Member(member_id, name, set())
        self.members[member_id] = member

    def borrow_book(self, member_id: str, book_id: str, borrow_date: date):

        if member_id not in self.members:
            raise ValueError("Member not found")

        if book_id not in self.books:
            raise ValueError("Book not found")

        member = self.members[member_id]
        book = self.books[book_id]

        book.borrow()
        member.borrow_book(book_id)

        record = BorrowRecord(member_id, book_id, borrow_date)
        self.records.append(record)

    def return_book(self, member_id: str, book_id: str, return_date: date):

        if member_id not in self.members:
            raise ValueError("Member not found")

        if book_id not in self.books:
            raise ValueError("Book not found")

        member = self.members[member_id]
        book = self.books[book_id]

        member.return_book(book_id)
        book.return_book()

        for record in self.records:
            if record.book_id == book_id and record.member_id == member_id and record.return_date is None:
                record.return_date = return_date
                break
