class Car:
    def __init__(self, name):
        self.name = name

    # def __str__(self):
    #     return "Car('Hello \n World')"

    def __repr__(self):
        return "Car('Hello \n World')"

c = Car("BMW")

# print(c)        # __str__
# print(repr(c))  # __repr__


print("Hello \n World")  # normal print
print(repr("Hello \n World"))  # using repr to show the string with escape characters