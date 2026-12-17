Library Manager Project

1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is an abstract parent class because it provides common properties and methods for Book, Magazine and DVD. It also forces every child class to implement its own late_fee() method. If DVD does not implement this method, Python raises a TypeError when we try to create a DVD object.

2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

When we try to access item.__available from outside the class, Python raises an AttributeError because it is a private attribute. We use is_available() because it provides a safe and proper way to check whether an item is available without directly accessing the private variable.

3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class attribute shared by all objects, and it keeps track of the total number of library items created. self.title is an instance attribute, which means every individual book, magazine or DVD has its own title.