
# Custom Exception
class BookNotAvailableError(Exception):
    pass


# Library Class
class Library:
    def __init__(self):
        self.books = {
            "Python": True,
            "Java": True,
            "C++": True
        }

    def issue_book(self, book):
        if book not in self.books:
            print("Book not found!")
        elif not self.books[book]:
            raise BookNotAvailableError(book + " is already issued!")
        else:
            self.books[book] = False
            print(book, "issued successfully!")


# Main Program
library = Library()

try:
    library.issue_book("Python")
    library.issue_book("Python")
    library.issue_book("HTML")

except BookNotAvailableError as e:
    print("Error:", e)
