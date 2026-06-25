from abc import ABC, abstractmethod

class Displayable(ABC):
    @abstractmethod
    def show_info(self):
        pass

class Book(Displayable):
    def __init__(self, book_id: str, title: str, author: str, quantity: int):
        self.id = book_id
        self.title = title
        self.author = author
        self.__quantity = quantity  # Encapsulation: ẩn thuộc tính số lượng

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Số lượng không thể là số âm!")
        self.__quantity = value

    def show_info(self):
        # Polymorphism: đa hình hiển thị thông tin sách
        return f"{self.id} | {self.title} | {self.author} | {self.quantity}"