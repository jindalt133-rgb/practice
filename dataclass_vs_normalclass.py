# class person():
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def __repr__(self):
#         return f"person(name={self.name}, age={self.age})"
#     def __eq__(self, other):
#         if isinstance(other, person):
#             return self.name == other.name and self.age == other.age
#         return False
#     def __hash__(self):
#         return hash((self.name, self.age))
    
# ob1 = person("Alice", 30)
# ob2 = person("Alice", 30)
# print(ob1)
# print(ob1 == ob2)  #checks the value equality
# print(ob1 is ob2) #checkks the memory location





from dataclasses import dataclass

@dataclass(frozen= False)
class Person:
    name: str
    age: int

ob1 = Person("Alice", 30)
ob2 = Person("Alice", 30)
print(ob1)
print(ob1 == ob2)  # checks the value equality
print(ob1 is ob2)  # checks the memory location