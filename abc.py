# from abc import ABC, abstractmethod

# class Shape(ABC):    # Uses ABCMeta internally
#     @abstractmethod
#     def area(self):
#         pass

# class Square(Shape):
#     def area(self):
#         return 25

# s = Square()     # ✔ works because 'area' is implemented
# print(s.area())


from abc import ABC

class Animal(ABC):
    pass

class RobotDog:
    pass

Animal.register(RobotDog)
