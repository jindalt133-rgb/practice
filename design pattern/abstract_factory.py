# # Abstract Products
# class Chair:
#     def sit(self):
#         pass

# class Sofa:
#     def lie(self):
#         pass

# # Concrete Products
# class ModernChair(Chair):
#     def sit(self):
#         print("Sitting on a modern chair.")

# class VictorianChair(Chair):
#     def sit(self):
#         print("Sitting on a victorian chair.")

# class ModernSofa(Sofa):
#     def lie(self):
#         print("Lying on a modern sofa.")

# class VictorianSofa(Sofa):
#     def lie(self):
#         print("Lying on a victorian sofa.")

# # Abstract Factory
# class FurnitureFactory:
#     def create_chair(self):
#         pass
#     def create_sofa(self):
#         pass

# # Concrete Factories
# class ModernFurnitureFactory(FurnitureFactory):
#     def create_chair(self):
#         return ModernChair()
#     def create_sofa(self):
#         return ModernSofa()

# class VictorianFurnitureFactory(FurnitureFactory):
#     def create_chair(self):
#         return VictorianChair()
#     def create_sofa(self):
#         return VictorianSofa()

# # Client Code
# def get_furniture(factory):
#     chair = factory.create_chair()
#     sofa = factory.create_sofa()
#     chair.sit()
#     sofa.lie()

# # Usage
# modern_factory = ModernFurnitureFactory()
# victorian_factory = VictorianFurnitureFactory()

# get_furniture(modern_factory)      # Output: Sitting on a modern chair. Lying on a modern sofa.
# get_furniture(victorian_factory)   # Output: Sitting on a victorian chair. Lying on a victorian sofa.





import random
from typing import Type

class Pet:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        raise NotImplementedError

class Dog(Pet):
    def speak(self) -> None:
        print("woof")

    def __str__(self) -> str:
        return f"Dog<{self.name}>"

class Cat(Pet):
    def speak(self) -> None:
        print("meow")

    def __str__(self) -> str:
        return f"Cat<{self.name}>"

class PetShop:
    """A pet shop"""

    def __init__(self, animal_factory: Type[Pet]) -> None:
        """pet_factory is our abstract factory.  We can set it at will."""
        self.pet_factory = animal_factory

    def buy_pet(self, name: str) -> Pet:
        """Creates and shows a pet using the abstract factory"""
        pet = self.pet_factory(name)
        print(f"Here is your lovely {pet}")
        return pet

if __name__ == "__main__":
    animals = [Dog, Cat]
    random_animal: Type[Pet] = random.choice(animals)

    shop = PetShop(random_animal)
    pet = shop.buy_pet("Buddy")
    pet=shop.buy_pet("Lucy")
    pet.speak()