# Singly Linked List in Python

This repository contains a simple implementation of a **singly linked list** in Python.  
The `Lstval` class acts like a lightweight list structure built from nodes, useful for learning data structures or experimenting with linked list operations.

---

## Features

- **Insert values at the end** (`insertval`)  
- **Insert at a specific index** (`insertitem`)  
- **Remove node at a given index** (`removeitem`)  
- **Convert a Python list into a linked list** (`convert`)  
- **Get the length** of the linked list (`get_length`)  
- **Print all elements** (`prnt`)  

---

## Usage Example

You can either use the `if __name__ == "__main__":` block in `linkedlist.py` or create a new file (e.g., `main.py`) to test the linked list:

```python
from linkedlist import Lstval

# Initialize linked list
lst = Lstval()

# Convert a Python list into a linked list
lst.convert([1, 5, 7, 6, 4, 3])
lst.prnt()
# Output: 1 --> 5 --> 7 --> 6 --> 4 --> 3 --> Null

# Remove item at index 1
lst.removeitem(1)
lst.prnt()
# Output: 1 --> 7 --> 6 --> 4 --> 3 --> Null

# Insert item at index 2
lst.insertitem(2, 16)
lst.prnt()
# Output: 1 --> 7 --> 16 --> 6 --> 4 --> 3 --> Null

# Insert item at the end
lst.insertitem(lst.get_length(), 10)
lst.prnt()
# Output: 1 --> 7 --> 16 --> 6 --> 4 --> 3 --> 10 --> Null

# Print length of list
print("Length of linked list:", lst.get_length())
# Output: Length of linked list: 7
