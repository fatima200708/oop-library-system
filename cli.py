from src.library import Library
from datetime import date
lib = Library()
while True:

    print("\nLibrary Menu")
    print("1 Add Book")
    print("2 Add Member")
    print("3 Borrow Book")
    print("4 Return Book")
    print("5 Exit")

    choice = input("Choose option: ")
    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")

        lib.add_book(book_id, title, author)
        print("Book added successfully")
    elif choice == "2":
        member_id = input("Enter Member ID: ")
        name = input("Enter Name: ")

        lib.add_member(member_id, name)
        print("Member added successfully")
    elif choice == "3":
        member_id = input("Enter Member ID: ")
        book_id = input("Enter Book ID: ")

        lib.borrow_book(member_id, book_id, date.today())
        print("Book borrowed successfully")
    elif choice == "4":
        member_id = input("Enter Member ID: ")
        book_id = input("Enter Book ID: ")

        lib.return_book(member_id, book_id, date.today())
        print("Book returned successfully")
    elif choice == "5":
        print("Goodbye")
        break
