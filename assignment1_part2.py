
class Book:
    def __init__(self, title="", author=""):
        self.title = title
        self.author = author
    
    def display(self):
        return f"{self.title}, written by {self.author}"

if __name__ == "__main__":
    Book1 = Book("Harry Potter and the Goblet of Fire", "J.K. Rowling")
    Book2 = Book("Ivanhoe: A Romance", "Walter Scott")

    print(Book1.display())
    print(Book2.display())
    
    
