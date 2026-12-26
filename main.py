# main.py
from models import Book, DVD, LibraryItem, Magazine, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 45)
dvd = DVD("The Computer Age", 3, 120)

alice = Member("Alice", 101)               # uses the default limit of 3
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
print("--- Borrowing ---")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow-limit error and not-borrowed error
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: Bob's limit is 1
except ValueError as e:
    print("Could not borrow:", e)

print("Alice has:", alice.borrowed_titles())
print("Bob has:", bob.borrowed_titles())

print("\n--- Returning ---")
try:
    fee = alice.return_item(book, days_late=4)
    print(f"Alice returned '{book.title}' 4 days late, fee: Rs {fee}")
    fee = bob.return_item(magazine)  # on time: days_late defaults to 0
    print(f"Bob returned '{magazine.title}' on time, fee: Rs {fee}")
    bob.return_item(dvd)  # should fail: Bob never borrowed it
except ValueError as e:
    print("Could not return:", e)

# 3. Polymorphism: one loop, no type checks
print("\n--- Late fees ---")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Class attribute shared by all objects
print("\n--- Class attribute ---")
print("Total items created:", LibraryItem.total_items)

# 5. Abstraction: the parent class cannot be instantiated
print("\n--- Abstraction ---")
try:
    LibraryItem("x", 1)
except TypeError as e:
    print("TypeError:", e)

# 6. Encapsulation: private data is only reachable through methods
print("\n--- Encapsulation ---")
try:
    print(book.__available)
except AttributeError as e:
    print("AttributeError:", e)
print("Using is_available():", book.is_available())
