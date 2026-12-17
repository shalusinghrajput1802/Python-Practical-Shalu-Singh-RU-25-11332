# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 3
# Question Number: 3.3

from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        if not Book.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits (hyphens allowed).")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, keyword):
        keyword = keyword.casefold()
        return [book for book in self.catalog.values()
                if keyword in book.title.casefold()
                or keyword in book.author.casefold()]

    def issue_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.catalog.get(isbn)
        if member is None:
            print("Member not found.")
            return
        if book is None:
            print("Book not found.")
            return
        if not book.available:
            print("Book is currently unavailable.")
            return
        if len(member.borrowed_books) >= 3:
            print("Borrowing limit reached (maximum 3 books).")
            return
        book.available = False
        member.borrowed_books.append((isbn, date.today()))
        self.transactions.append(f"Issued {isbn} to {member_id} on {date.today()}")
        print("Book issued successfully.")

    def return_book(self, member_id, isbn, days_kept):
        member = self.members.get(member_id)
        book = self.catalog.get(isbn)
        if member is None or book is None:
            print("Member or book not found.")
            return
        record = next((item for item in member.borrowed_books if item[0] == isbn), None)
        if record is None:
            print("This member has not borrowed that book.")
            return
        late_days = max(0, days_kept - self.default_loan_days)
        fine = late_days * 5
        member.fine_balance += fine
        member.borrowed_books.remove(record)
        book.available = True
        self.transactions.append(f"Returned {isbn} by {member_id}; fine Rs.{fine}")
        print(f"Book returned. Late fine: Rs. {fine:.2f}")

library = Library()
library.add_book(Book("1234567890", "Python Basics", "A. Author"))
library.add_book(Book("9781234567890", "Learning OOP", "B. Writer"))
library.add_book(Book("9876543210", "Data Science Intro", "C. Teacher"))
library.add_member(Member("M101", "Shalu"))
library.add_member(Member("M102", "Student Two"))

while True:
    print("\n----- LIBRARY MENU -----")
    print("1. Search book  2. Issue book  3. Return book")
    print("4. Show member details  5. Show transaction log  0. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        keyword = input("Enter title or author: ")
        matches = library.search(keyword)
        for book in matches:
            print(book.isbn, "-", book.title, "by", book.author,
                  "| Available:", book.available)
        if not matches:
            print("No matching books.")
    elif choice == "2":
        library.issue_book(input("Member ID: "), input("ISBN: "))
    elif choice == "3":
        member_id = input("Member ID: ")
        isbn = input("ISBN: ")
        days = int(input("How many days was the book kept? "))
        library.return_book(member_id, isbn, days)
    elif choice == "4":
        member = library.members.get(input("Member ID: "))
        if member:
            print("Name:", member.name)
            print("Borrowed books:", member.borrowed_books)
            print("Fine balance: Rs.", member.fine_balance)
        else:
            print("Member not found.")
    elif choice == "5":
        for entry in library.transactions:
            print(entry)
    elif choice == "0":
        print("Thank you for using the library system.")
        break
    else:
        print("Invalid choice.")
