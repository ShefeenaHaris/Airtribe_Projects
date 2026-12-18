from models import Book, LibraryItem, Member, Magazine, DVD 


book = Book("Python 101", 1, "A. Rao")
book1= Book("Python Advanced", 4, "B. Rao")
magazine = Magazine("Python Magazine", 2, 100)
dvd = DVD("Python DVD", 3, 120)
 
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


#error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)


try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: borrowing limit reached
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.return_item(book)  # should fail: Bob didn't borrow the book
except ValueError as e:
    print("Could not return:", e)  

try:
    fee = alice.return_item(book, days_late=3)
    print("Alice returned the book. Late fee: Rs", fee)
except ValueError as e:
    print("Could not return:", e)


#loop polymorphism
items = [book, magazine, dvd]  
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))


# 4. Class attribute shared by all objects
print("Total items created:", LibraryItem.total_items)


# print(book1.__available)  this will raise an AttributeError because __available is a private attribute

print(f"Book Availability: {book1.is_available()}")

alice.borrow(book1)
print(f"Book Availability: {book1.is_available()}")


    