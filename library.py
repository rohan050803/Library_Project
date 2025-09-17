from abc import ABC, abstractmethod

class LibraryItem(ABC):
    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.available = True

    @abstractmethod
    def borrow_item(self):
        pass

    @abstractmethod
    def return_item(self):
        pass

    def display_info(self):
        print(f"ID: {self.item_id}, Title: {self.title}, Available: {self.available}")

class Book(LibraryItem):
    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def borrow_item(self):
        if self.available:
            self.available = False
            print(f"Book '{self.title}' borrowed.")
        else:
            print(f"Book '{self.title}' is currently not available.")

    def return_item(self):
        self.available = True
        print(f"Book '{self.title}' returned.")

class Magazine(LibraryItem):
    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def borrow_item(self):
        if self.available:
            self.available = False
            print(f"Magazine '{self.title}' (Issue {self.issue_number}) borrowed.")
        else:
            print(f"Magazine '{self.title}' is not available.")

    def return_item(self):
        self.available = True
        print(f"Magazine '{self.title}' returned.")

class DVD(LibraryItem):
    def __init__(self, title, item_id, duration):
        super().__init__(title, item_id)
        self.duration = duration

    def borrow_item(self):
        if self.available:
            self.available = False
            print(f"DVD '{self.title}' borrowed.")
        else:
            print(f"DVD '{self.title}' is currently unavailable.")

    def return_item(self):
        self.available = True
        print(f"DVD '{self.title}' returned.")

class Library:
    def __init__(self):
        self.items = []

    def add_item(self, item: LibraryItem):
        self.items.append(item)
        print(f"Added '{item.title}' to library.")

    def show_all_items(self):
        for item in self.items:
            item.display_info()

# Create library
library = Library()

# Create items
book1 = Book("Python Programming", 101, "Guido van Rossum")
mag1 = Magazine("National Geographic", 202, 45)
dvd1 = DVD("Interstellar", 303, "2h 49m")

# Add items to library
library.add_item(book1)
library.add_item(mag1)
library.add_item(dvd1)

print("\n--- All Library Items ---")
library.show_all_items()

print("\n--- Borrowing Items ---")
book1.borrow_item()
dvd1.borrow_item()

print("\n--- Returning Items ---")
book1.return_item()

print("\n--- Final Status ---")
library.show_all_items()
