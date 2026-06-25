from book import Book
from student import Student

class Library:
    def __init__(self):
        self.books = {}
        self.students = {}

    # --- Quản lý Sách ---
    def add_book(self, book_id, title, author, quantity):
        if book_id in self.books:
            raise ValueError("Mã sách đã tồn tại!")
        self.books[book_id] = Book(book_id, title, author, quantity)

    def view_books(self):
        if not self.books:
            print("Thư viện hiện chưa có sách.")
        for book in self.books.values():
            print(book.show_info())

    def search_book(self, book_id):
        if book_id not in self.books:
            raise KeyError("Book not found")
        return self.books[book_id]

    def delete_book(self, book_id):
        if book_id not in self.books:
            raise KeyError("Book not found")
        del self.books[book_id]

    # --- Quản lý Sinh viên ---
    def add_student(self, student_id, name, class_name):
        if student_id in self.students:
            raise ValueError("Mã sinh viên đã tồn tại!")
        self.students[student_id] = Student(student_id, name, class_name)

    def view_students(self):
        if not self.students:
            print("Danh sách sinh viên trống.")
        for student in self.students.values():
            print(student.show_info())

    def search_student(self, student_id):
        if student_id not in self.students:
            raise KeyError("Student not found")
        return self.students[student_id]

    def delete_student(self, student_id):
        if student_id not in self.students:
            raise KeyError("Student not found")
        del self.students[student_id]

    # --- Mượn & Trả sách ---
    def borrow_book(self, book_id):
        book = self.search_book(book_id)
        if book.quantity <= 0:
            raise ValueError("Sách đã hết, không thể mượn!")
        book.quantity -= 1

    def return_book(self, book_id):
        book = self.search_book(book_id)
        book.quantity += 1