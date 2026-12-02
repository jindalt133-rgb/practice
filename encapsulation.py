class Student:
    def __init__ (self,name,rollno,age):
        self.name= name
        self._rollno= rollno
        self.__age= age
    def get_age(self):
        return self.__age
    def set_age(self,age):
        if age>35:
            print("Invalid age given... age should be less than 35")
        else:
            self.__age=age

#     def __display(self):
#         print(f"name is {self.name}. roll no is {self._rollno} and age is {self.__age}")
#     def displayprivatefunction(self):
#         self.__display() # calling private function within the class not outside the class
# class Branch(Student):
#     def show(self):
#         print(f"My age is {self.__age}")

s1=Student("Rahul",20,90)
print(s1.get_age())
s1.set_age(34)
print(s1.get_age())
# s1.displayprivatefunsction()
# s1._Student__display()# name mangling


# b1=Branch("Rahul",20,90)
# b1.show() # AttributeError: 'Branch' object has no attribute '_Branch__age'
    
