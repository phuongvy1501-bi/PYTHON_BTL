import sys
from library import Library

def main():
    library = Library()

    # Dữ liệu mẫu ban đầu (nếu cần)
    library.add_book("B01", "Python Basic", "Nguyễn Văn A", 10)
    library.add_book("B02", "OOP Python", "Trần Văn B", 5)
    library.add_student("SV01", "Lê Thị C", "IT01")

    while True:
        print("\n" + "="*10 + " LIBRARY MANAGEMENT " + "="*10)
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Add Student")
        print("6. View Students")
        print("7. Search Student")
        print("8. Delete Student")
        print("9. Borrow Book")
        print("10. Return Book")
        print("0. Exit")
        
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print("Lỗi: Nhập sai kiểu dữ liệu! Vui lòng nhập số nguyên (0-10).")
            continue

        if choice == 0:
            print("Cảm ơn đại ka đã sử dụng hệ thống. Tạm biệt!")
            break

        elif choice == 1:
            book_id = input("Nhập mã sách: ").strip()
            title = input("Nhập tên sách: ").strip()
            author = input("Nhập tác giả: ").strip()
            try:
                quantity = int(input("Nhập số lượng: "))
                library.add_book(book_id, title, author, quantity)
                print("Đã thêm sách thành công!")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == 2:
            print("\n--- DANH SÁCH SÁCH ---")
            library.view_books()

        elif choice == 3:
            book_id = input("Nhập mã sách cần tìm: ").strip()
            try:
                book = library.search_book(book_id)
                print("Đã tìm thấy sách:")
                print(book.show_info())
            except KeyError:
                print("Lỗi: Book not found!")

        elif choice == 4:
            book_id = input("Nhập mã sách cần xóa: ").strip()
            try:
                library.delete_book(book_id)
                print("Đã xóa sách thành công!")
            except KeyError:
                print("Lỗi: Book not found!")

        elif choice == 5:
            student_id = input("Nhập mã sinh viên: ").strip()
            name = input("Nhập họ tên: ").strip()
            class_name = input("Nhập lớp: ").strip()
            try:
                library.add_student(student_id, name, class_name)
                print("Đã thêm sinh viên thành công!")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == 6:
            print("\n--- DANH SÁCH SINH VIÊN ---")
            library.view_students()

        elif choice == 7:
            student_id = input("Nhập mã sinh viên cần tìm: ").strip()
            try:
                student = library.search_student(student_id)
                print("Đã tìm thấy sinh viên:")
                print(student.show_info())
            except KeyError:
                print("Lỗi: Student not found!")

        elif choice == 8:
            student_id = input("Nhập mã sinh viên cần xóa: ").strip()
            try:
                library.delete_student(student_id)
                print("Đã xóa sinh viên thành công!")
            except KeyError:
                print("Lỗi: Student not found!")

        elif choice == 9:
            book_id = input("Nhập mã sách muốn mượn: ").strip()
            try:
                library.borrow_book(book_id)
                print("Mượn sách thành công! Số lượng sách đã giảm 1.")
            except KeyError:
                print("Lỗi: Book not found!")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == 10:
            book_id = input("Nhập mã sách muốn trả: ").strip()
            try:
                library.return_book(book_id)
                print("Trả sách thành công! Số lượng sách đã tăng 1.")
            except KeyError:
                print("Lỗi: Book not found!")
        
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 0 đến 10!")

if __name__ == "__main__":
    main()