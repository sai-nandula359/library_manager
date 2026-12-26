# Library Manager

A small program for a campus library that lends books, magazines and DVDs.

- `models.py`: the `LibraryItem`, `Book`, `Magazine`, `DVD` and `Member` classes
- `main.py`: a demo of every feature
- `output.txt`: the full console output of the final run

Run it from this folder with `python3 main.py` (on Windows, `python main.py`).
It needs Python 3.12 or later and no external packages.

## Reflection

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because the library never lends a plain "item", only a
book, magazine or DVD, and there is no single late fee rate that fits all of them.
Marking `late_fee()` with `@abstractmethod` forces every child class to write its own
version. If `DVD` forgot it, the class could still be defined, but creating a `DVD`
object would raise a `TypeError` because `DVD` would still be abstract.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Python raises an `AttributeError`, because name mangling stores the attribute as
`_LibraryItem__available`, so the name `__available` does not exist on the object.
We use `is_available()` because it lets other code read the value without changing it
by accident. The status then changes only through `mark_borrowed()` and
`mark_returned()`.

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute: there is one copy, shared by all
items, and it goes up by 1 each time any item is created. `self.title` is an instance
attribute set in `__init__`, so each object has its own value. In the demo,
`total_items` is 3 for the whole library, while each item has a different title.
