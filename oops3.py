# class A:
#     def __init__(self):
#         print("A")
#     def feature1(self):
#         print("Feature")
#     def feature2(self):
#         print("Features")
# class B(A):
#     def __init__(self):
#         super().__init__()
#         print("B")
#     def feature3(self):
#         print("Feature1")
#     def feature4(self):
#         print("Features1")  

# a=B() 





class FinalMeta(type):
    def __new__(mcs, name, bases, namespace):
        for base in bases:
            if isinstance(base, FinalMeta):
                raise TypeError(f"Cannot subclass final class {base.__name__}")
        return super().__new__(mcs, name, bases, namespace)

class FinalClass(metaclass=FinalMeta):
    pass

# This will raise an error!
class SubClass(FinalClass):
    pass  # TypeError: Cannot subclass final class FinalClass