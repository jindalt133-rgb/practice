class Student: #outerclass
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno
        self.lap=self.Laptop() #object of inner class [you can create object of the inner calss inside outer class]
    def show(self):
        print(self.name, self.rollno)
        self.lap.show()
    
    class Laptop: #inner class
        def __init__(self):
            self.brand ="HP"
            self.cpu="i5"
            self.ram=15
        def show(self):
            print(self.brand, self.cpu, self.ram)
    
s1=Student("Navin",20)
s1.show()
# print(s1.lap.brand)
# lap= Student.Laptop() #you can provoide object of inner class outside the outer class provided you use class name to call it
# print(lap.brand)''


s1.show()
