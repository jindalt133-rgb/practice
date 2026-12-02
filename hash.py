class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        if isinstance(other, Person):
            return self.name == other.name and self.age == other.age
        return False

    def __hash__(self):
        return hash((self.name, self.age))  # hash a tuple of attributes

# Usage
p1 = Person("Alice", 25)
p2 = Person("Alice", 25)
p3 = Person("Bob", 30)

# Adding to a set
people_set = {p1, p2, p3}
print(len(people_set))  # 2, because p1 and p2 are equal

# Using as dictionary keys
people_dict = {p1: "Engineer", p3: "Doctor"}
print(people_dict[p2])  # "Engineer" (p2 is equal to p1)