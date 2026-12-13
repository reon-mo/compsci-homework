class Book:
    total_books = 0  # Static variable to count total books

    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author
        self._availability = True  # Private attribute for availability
        Book.total_books += 1  # Increment total books count

    @property
    def availability(self) -> bool:
        return self._availability

    @availability.setter
    def availability(self, is_available: bool):
        self._availability = is_available

class Member:
    def __init__(self, name: str):
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book: Book):
        if book.availability:
            self.borrowed_books.append(book)
            book.availability = False
            print(f"{self.name} borrowed '{book.title}'.")
        else:
            print(f"Sorry, '{book.title}' is currently unavailable.")

    def return_book(self, book: Book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.availability = True
            print(f"{self.name} returned '{book.title}'.")
        else:
            print(f"{self.name} did not borrow '{book.title}'.")

class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book: Book):
        self.books.append(book)
        print(f"Added '{book.title}' by {book.author} to the library.")

    def register_member(self, member: Member):
        self.members.append(member)
        print(f"Registered member: {member.name}")

    def display_available_books(self):
        print("Available books:")
        for book in self.books:
            if book.availability:
                print(f"- {book.title} by {book.author}")

class StudentMember(Member):
    def __init__(self, name: str):
        super().__init__(name)
        self.borrow_limit = 3  # Students can borrow up to 3 books

    def borrow_book(self, book: Book):
        if len(self.borrowed_books) < self.borrow_limit:
            super().borrow_book(book)
        else:
            print(f"{self.name} has reached the borrowing limit of {self.borrow_limit} books.")

class TeacherMember(Member):
    def __init__(self, name: str):
        super().__init__(name)
        self.borrow_limit = 5  # Teachers can borrow up to 5 books

    def borrow_book(self, book: Book):
        if len(self.borrowed_books) < self.borrow_limit:
            super().borrow_book(book)
        else:
            print(f"{self.name} has reached the borrowing limit of {self.borrow_limit} books.")

library = Library()

book1 = Book("How to become a shrimp", "Arch Bishop")
book2 = Book("The Art of learning to be a shrimp", "Big Shrimpy")

member1 = StudentMember("Reon")
member2 = TeacherMember("Mattia")

library.add_book(book1)
library.add_book(book2)
library.register_member(member1)
library.register_member(member2)

