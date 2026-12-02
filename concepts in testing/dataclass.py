from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int


u = User("Tisha", "twenty")  # This will raise a TypeError because age is expected to be an int, but a string is provided.
print(u)