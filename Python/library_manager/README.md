# Campus Library Manager

## Project Overview

Campus Library Manager is a Python console-based application designed to manage library items such as books, magazines, and DVDs. It allows library members to borrow and return items, checks item availability, calculates late fees, and handles invalid operations using exceptions.

## Project Structure


library_manager/
│
├── main.py
├── models.py
├── README.md
└── output.txt


## Features

- **Abstract Class:** Uses `LibraryItem` as an abstract parent class for all library items.
- **Inheritance:** Implements `Book`, `Magazine`, and `DVD` as child classes.
- **Polymorphism:** Each item type implements its own `late_fee()` method.
- **Encapsulation:** Keeps item availability and a member's borrowed-item list private.
- **Exception Handling:** Uses `ValueError` to handle invalid borrowing and returning operations.
- **Class Attributes:** Uses `total_items` to track the number of library items created.
- **Borrowing Limit:** Restricts the number of items a member can borrow.

## Late Fee Details

-->Book: Rs 2 per day

-->Magazine: Rs 1 per day

-->DVD: Rs 5 per day

## How to Run the Project

**Requirements:** Python 3.12 or later. No external packages are required.

1. Open the project folder in the terminal.
2. Run the following command:

    python main.py


## Reflection Questions

### 1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is an abstract class because it provides common attributes and methods for all library items, while each child class implements its own late-fee calculation. If the DVD class does not implement the abstract method late_fee() , Python raises a TypeError when we try to create a DVD object.

### 2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

Encapsulation is used to protect the internal data of an object. When we try to access item.__available from outside the class, Python raises an AttributeError because of name mangling. We use the public method is_available() to check the item's availability without directly accessing its private attribute.

### 3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class attribute shared by all objects of the LibraryItem child classes, and it tracks the total number of items created. self.title is an instance attribute, so each library item object has its own title.

 