class shape:
    def __init__(self,x,y):
        self.x=x
        self.y=y
class Serializer: # this is a mixin class
    def serialize(self): # used to store the data value in dict or json file
        print (",".join([f"{k}={v}" for k,v in self.__dict__.items()]))

class rectangle(shape, Serializer):
    def __init__(self,x,y,width,height):
        super().__init__(x,y)
        self.width=width
        self.height=height
class circle(shape,Serializer):
    def __init__(self, x,y,radius):
        super().__init__(x,y)
        self.radius=radius

r1=rectangle(0,0,15,19)
c1=circle(0,0,40)
r1.serialize()
c1.serialize()
        

