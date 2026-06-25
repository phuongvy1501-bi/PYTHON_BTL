from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, person_id: str, name: str):
        self.id = person_id
        self.name = name

    @abstractmethod
    def show_info(self):
        pass

class Student(Person):
    def __init__(self, student_id: str, name: str, class_name: str):
        super().__init__(student_id, name)
        self.class_name = class_name

    def show_info(self):
        # Polymorphism: đa hình hiển thị thông tin sinh viên
        return f"Mã SV: {self.id} | Họ tên: {self.name} | Lớp: {self.class_name}"