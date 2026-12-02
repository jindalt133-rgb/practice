# # single level 
# class A:
#     def feature1(self):
#         print("Feature")
#     def feature2(self):
#         print("Features")
# class B(A):
#     def feature3(self):
#         print("Feature1")
#     def feature4(self):
#         print("Features1")
# class C(B):#Multilevel inheritance
#     def feature5(self):
#         print("feature2")
# a1= A()
# a1.feature1()
# a1.feature2()
# b1=B()
# b1.feature1()
# b1.feature2()
# b1.feature3()
# b1.feature4()
# c=C()
# c.feature1()
# c.feature2()
# c.feature3()
# c.feature4()
# c.feature5()



class Dog:
    def speak(self):
        print("Bark!")

class Cat:
    def speak(self):
        print("Meow!")

def animal_sound(animal):
    animal.speak()  # Duck typing: Bas speak() method hona chahiye

dog = Dog()
cat = Cat()

animal_sound(dog)  # Output: Bark!
animal_sound(cat)