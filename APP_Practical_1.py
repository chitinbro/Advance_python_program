class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def display_info(self):
        print(f"Title: {self.title}, Author: {self.author}, Available: {self.available}")

class Patron:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

class Library:
    def __init__(self):
        self.books = []
        self.patrons = []

    def add_book(self, book):
        self.books.append(book)
        print(f"{book.title} added to the library.")

    def display_books(self):
        for book in self.books:
            book.display_info()
            
    def book_borrow(self, patron, book):
        if book in self.books and book.available:
            book.available = False
            patron.borrowed_books.append(book)
            print(f"{patron.name} borrowed {book.title}.")
        else:
            print(f"{book.title} is not available for borrowing.")
            
    def book_return(self, patron, book):
        if book in patron.borrowed_books:
            book.available = True
            patron.borrowed_books.remove(book)
            print(f"{patron.name} returned {book.title}.")
        else:
            print(f"{patron.name} does not have {book.title} to return.")
            
    def register_patron(self, patron):
        self.patrons.append(patron)
        print(f"{patron.name} registered as a patron.")
        
    def display_patrons(self):
        for patron in self.patrons:
            print(f"Patron Name: {patron.name}, Borrowed Books: {[book.title for book in patron.borrowed_books]}")

# --- Testing the Code ---
library = Library()
book1 = Book("Python Programming", "Guido van Rossum")
book2 = Book("Java Programming", "James Gosling")
book3 = Book("C Programming", "Dennis Ritchie")

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
print()

patron1 = Patron("Rahul")
patron2 = Patron("Priya")
library.register_patron(patron1)
library.register_patron(patron2)
print()

library.book_borrow(patron1, book1)
library.book_borrow(patron2, book2)
library.book_borrow(patron2, book1) # Should fail, Rahul has it
print()

library.book_return(patron1, book1)
library.book_borrow(patron2, book1) # Should succeed now
print()

print("-------- Final Status --------")
library.display_books()
library.display_patrons()