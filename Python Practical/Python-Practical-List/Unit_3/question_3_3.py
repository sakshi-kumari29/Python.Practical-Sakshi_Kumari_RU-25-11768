"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 3
Question Number: 3.3
"""

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = []
        self.fine = 0

class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)

    def issue_book(self, isbn, member):
        for book in self.books:
            if book.isbn == isbn and book.available:
                if len(member.borrowed) >= 3:
                    print("Borrowing limit reached.")
                    return
                book.available = False
                member.borrowed.append((book, date.today()))
                self.log.append("Issued " + book.title + " to " + member.name)
                print("Book issued.")
                return
        print("Book not available.")

    def return_book(self, isbn, member, days_kept):
        for item in member.borrowed:
            book, issue_date = item
            if book.isbn == isbn:
                late_days = max(0, days_kept - self.loan_days)
                fine = late_days * 2
                member.fine += fine
                member.borrowed.remove(item)
                book.available = True
                self.log.append("Returned " + book.title)
                print("Book returned. Fine:", fine)
                return
        print("This member has not borrowed that book.")

    def search(self, word):
        for book in self.books:
            if word.lower() in book.title.lower() or word.lower() in book.author.lower():
                print(book.title, "-", book.author,
                      "- Available" if book.available else "- Issued")

library = Library()
member = Member(1, "Student")
library.add_book(Book("1234567890", "Python Basics", "John"))
library.add_book(Book("1234567891", "Learning OOP", "Smith"))

while True:
    print("\n1.Search 2.Issue 3.Return 4.Show log 0.Exit")
    choice = input("Choose: ")
    if choice == "0":
        break
    elif choice == "1":
        library.search(input("Enter title or author: "))
    elif choice == "2":
        library.issue_book(input("Enter ISBN: "), member)
    elif choice == "3":
        isbn = input("Enter ISBN: ")
        days = int(input("How many days was the book kept? "))
        library.return_book(isbn, member, days)
    elif choice == "4":
        print("\n".join(library.log) if library.log else "No transactions yet.")
    else:
        print("Invalid choice")
