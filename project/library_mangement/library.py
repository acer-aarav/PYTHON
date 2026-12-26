from project.library_mangement.book import book
from project.library_mangement.student import student


class library:

    def __init__(self):
        self.books = []
        self.student = []

    def add_book(self, book):
        for b in self.books:
            if b.book_id == book.book_id:
                print("book id already exits")
                return

        self.books.append(book)
        print("book added successfully")

    def add_student(self, student):
        for s in self.student:
            if s.student_id == student.student_id:
                print("student id already exists")
                return

        self.student.append(student)
        print("student added successfully")

    def display_book(self):
        if not self.books:
            print("no book available")
            return

        for book in self.books:
            book.display_info()
            print("--------------")


    def search_book(self,keyboard):
        found = False
        for book in self.books:
            if(str(book.book_id)==str(keyboard)or keyboard.lower() in book.title.lower()):
                book.display_info()
                found = True
            if not found:
                print("book not found") 
                           
     
             




