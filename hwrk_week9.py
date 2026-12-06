class Book:
    def __init__(self, title, author, genre, is_borrowed = False):
        self.title = title
        self.author = author
        self.genre = genre
        self.__is_borrowed = is_borrowed
        self.__borrowedhistory = []


    def borrow_book(self):
        if self.__is_borrowed == False:
            self.__is_borrowed = True
            self.__borrowedhistory.append(input("What is your full name?"))
            print("Book borrowed succesfully")
            if horror_library.find_book(self) == True:
                horror_library.remove_book(self)
            elif scifi_library.find_book(self) == True:
                scifi_library.remove_book(self)
            elif fantasy_library.find_book(self) == True:
                fantasy_library.remove_book(self)
            elif others_library.find_book(self) == True:
                fantasy_library.remove_book(self)
        else:
            print("Book is already borrowed")

    def return_book(self):
        if self.__is_borrowed == True:
            self.__is_borrowed = False
            print("Book returned succesfully")
        else:
            print("Book was already in our library")

    def info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Genre: {self.genre}")


    def check_borrowedhistory(self):
        print(f"Borrowed by: {self.__borrowedhistory}")

class Library:
    def __init__(self, name):
        self.name = name
        self.__books = []

    def add_book(self, book):
        self.__books.append(book)

    def remove_book(self, book):
        self.__books.remove(book)

    def display_books(self):
        print(f"Books in {self.name}:")
        for book in self.__books:
            print(f"- {book.title} by {book.author}")

    def find_book(self, book):
        for i in self.__books:
            if i.title == book.title:
                return True
        return False

horror_library = Library("Horror Books")
scifi_library = Library("SciFi Books")
fantasy_library = Library("Fantasy Books")
others_library = Library("Other Books")

book1 = Book("Dune", "Frank Herbert", "Science Fiction")
book2 = Book("1984", "George Orwell", "Science Fiction")
book3 = Book("The Hobbit", "J.R.R. Tolkien", "Fantasy")
book4 = Book("Dracula", "Bram Stoker", "Horror")
book5 = Book("The Great Gatsby", "F. Scott Fitzgerald", "Fantasy")
book6 = Book("The Martian", "Andy Weir", "Science Fiction")
book7 = Book("Sherlock Holmes", "Arthur Conan Doyle", "Horror")
book8 = Book("It", "Stephen King", "Horror")
book9 = Book("The Hunger Games", "Suzanne Collins", "Fantasy")
book10 = Book("Frankenstein", "Mary Shelley", "Science Fiction")

books = [book1, book2, book3, book4, book5, book6, book7, book8, book9, book10]

for book in books:
    if book.genre == "Horror":
        horror_library.add_book(book)
    elif book.genre == "Science Fiction":
        scifi_library.add_book(book)
    elif book.genre == "Fantasy":
        fantasy_library.add_book(book)
    else:
        others_library.add_book(book)


# ----> TEST by chatgpt <---- (but code by me)

print("\n========== LIBRARY TESTING ==========")

# TEST 1: DISPLAY ALL LIBRARIES
print("\n--- DISPLAY BOOKS ---")
horror_library.display_books()
scifi_library.display_books()
fantasy_library.display_books()
others_library.display_books()


# TEST 2: BOOK INFORMATION
print("\n--- BOOK INFO ---")
book1.info()
book4.info()


# TEST 3: FIND BOOKS
print("\n--- FIND BOOKS ---")
print("Dracula found:", horror_library.find_book(book4))
print("Dune found in Horror:", horror_library.find_book(book1))
print("Dune found in SciFi:", scifi_library.find_book(book1))


# TEST 4: BORROW BOOKS
print("\n--- BORROW BOOK ---")
book4.borrow_book()
book4.borrow_book()  # Already borrowed


# TEST 5: BORROWING HISTORY
print("\n--- BORROWING HISTORY ---")
book4.check_borrowedhistory()


# TEST 6: RETURN BOOKS
print("\n--- RETURN BOOK ---")
book4.return_book()
book4.return_book()  # Already returned


# TEST 7: BORROW AGAIN
print("\n--- BORROW AGAIN ---")
book4.borrow_book()
book4.check_borrowedhistory()


# TEST 8: REMOVE BOOK
print("\n--- REMOVE BOOK ---")
if horror_library.find_book(book8):
    horror_library.remove_book(book8)

horror_library.display_books()


# TEST 9: ADD BOOK AGAIN
print("\n--- ADD BOOK ---")
horror_library.add_book(book8)
horror_library.display_books()

print("\n========== TESTING FINISHED ==========")
