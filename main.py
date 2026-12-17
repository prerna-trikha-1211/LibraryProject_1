from models import Book, Magazine, DVD, Member

# Create library items
book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 15)
dvd = DVD("Python Tutorial", 3, 120)

# Create members
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())

    bob.borrow(book)

except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.borrow(magazine)
    bob.borrow(dvd)

except ValueError as e:
    print("Could not borrow:", e)


# 3. Returning an item not borrowed

try:
    bob.return_item(book)

except ValueError as e:
    print("Could not return:", e)

# 4. Polymorphism: calculate late fees

items = [book, magazine, dvd]

for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 5. Class attribute shared by all objects

print("Total items created:", Book.total_items)

# 6. Testing encapsulation

try:
    print(book.__available)

except AttributeError as e:
    print("Cannot access private attribute:", e)

print("Book availability:", book.is_available())