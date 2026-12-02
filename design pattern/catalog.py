class Catalog:
    def __init__(self):
        self._items = {}

    def register(self, name, item):
        self._items[name] = item

    def get(self, name):
        return self._items.get(name)

# Example services/products
class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return f"Book: {self.title}"

class Movie:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return f"Movie: {self.title}"

# Usage
catalog = Catalog()
catalog.register("harry_potter", Book("Harry Potter and the Sorcerer's Stone"))
catalog.register("inception", Movie("Inception"))

item1 = catalog.get("harry_potter")
item2 = catalog.get("inception")

print(item1)  # Output: Book: Harry Potter and the Sorcerer's Stone
print(item2)  # Output: Movie: Inception