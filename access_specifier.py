class Student:
    def __init__ (self,name,rollno,age):
        self.name= name
        self._rollno= rollno
        self.__age= age
    def __display(self):
        print(f"name is {self.name}. roll no is {self._rollno} and age is {self.__age}")
    def displayprivatefunction(self):
        self.__display() # calling private function within the class not outside the class
class Branch(Student):
    def show(self):
        print(f"My age is {self.__age}")

s1=Student("Rahul",20,90)
s1.displayprivatefunction()
s1._Student__display()

# b1=Branch("Rahul",20,90)
# b1.show() # AttributeError: 'Branch' object has no attribute '_Branch__age'
    
