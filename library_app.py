import streamlit as st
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
        return f"ID: {self.item_id} | Title: {self.title} | Available: {self.available}"


class Book(LibraryItem):
    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def borrow_item(self):
        if self.available:
            self.available = False
            return f"Book '{self.title}' borrowed."
        return f"Book '{self.title}' is not available."

    def return_item(self):
        self.available = True
        return f"Book '{self.title}' returned."

class Magazine(LibraryItem):
    def __init__(self, title, item_id, issue_number):
        super().__init__(title, item_id)
        self.issue_number = issue_number

    def borrow_item(self):
        if self.available:
            self.available = False
            return f"Magazine '{self.title}' borrowed."
        return f"Magazine '{self.title}' is not available."

    def return_item(self):
        self.available = True
        return f"Magazine '{self.title}' returned."

class DVD(LibraryItem):
    def __init__(self, title, item_id, duration):
        super().__init__(title, item_id)
        self.duration = duration

    def borrow_item(self):
        if self.available:
            self.available = False
            return f"DVD '{self.title}' borrowed."
        return f"DVD '{self.title}' is not available."

    def return_item(self):
        self.available = True
        return f"DVD '{self.title}' returned."


class Library:
    def __init__(self):
        self.items = {}

    def add_item(self, item: LibraryItem):
        self.items[item.item_id] = item

    def get_all_items(self):
        return list(self.items.values())

    def get_item(self, item_id):
        return self.items.get(item_id, None)


st.set_page_config(page_title="Library Management System", layout="centered")
st.title(" Library Management System")


if "library" not in st.session_state:
    st.session_state.library = Library()

menu = st.sidebar.selectbox("Menu", ["Add Item", "Borrow Item", "Return Item", "View All Items"])

if menu == "Add Item":
    st.subheader(" Add New Library Item")
    item_type = st.selectbox("Select Type", ["Book", "Magazine", "DVD"])
    title = st.text_input("Title")
    item_id = st.text_input("Item ID")

    if item_type == "Book":
        author = st.text_input("Author")
    elif item_type == "Magazine":
        issue = st.text_input("Issue Number")
    else:
        duration = st.text_input("Duration (e.g. 2h 10m)")

    if st.button("Add Item"):
        if item_id and title:
            if item_type == "Book":
                item = Book(title, item_id, author)
            elif item_type == "Magazine":
                item = Magazine(title, item_id, issue)
            else:
                item = DVD(title, item_id, duration)
            st.session_state.library.add_item(item)
            st.success(f"{item_type} '{title}' added successfully!")
        else:
            st.error("Please provide both Title and Item ID.")

elif menu == "Borrow Item":
    st.subheader(" Borrow Library Item")
    item_id = st.text_input("Enter Item ID to Borrow")
    if st.button("Borrow"):
        item = st.session_state.library.get_item(item_id)
        if item:
            st.info(item.borrow_item())
        else:
            st.error("Item not found.")

elif menu == "Return Item":
    st.subheader(" Return Library Item")
    item_id = st.text_input("Enter Item ID to Return")
    if st.button("Return"):
        item = st.session_state.library.get_item(item_id)
        if item:
            st.info(item.return_item())
        else:
            st.error("Item not found.")

elif menu == "View All Items":
    st.subheader(" All Library Items")
    items = st.session_state.library.get_all_items()
    if items:
        for item in items:
            st.text(item.display_info())
    else:
        st.info("No items in the library.")
