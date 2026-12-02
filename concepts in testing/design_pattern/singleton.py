# def singleton(cls):
#     instances= {}
#     def get_instance(*args, **kwargs):
#         if cls not in instances:
#             instances[cls]= cls(*args, **kwargs)
#         return instances[cls]
#     return get_instance

# @singleton
# class DatabaseConnection:
#     def __init__(self):
#         self.connected= True
#         print("Database is connected")

# db1= DatabaseConnection()
# db2=DatabaseConnection()
# print(db1 is db2)




class singleton:
    _instance= None
    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance= super().__new__(cls)
        return cls._instance
    def __init__(self):
        if not hasattr(self, "_instance"):
            self._initialized=True
            print("Singleton initialized") 

s1= singleton()
s2= singleton()
print(id(s1), id(s2))
print(s1 is s2)



'''-----------------------------Borg/Monostate Pattern ----------------------------------'''

class Borg:
    _shared_stat= {}
    def __new__(cls, *args, **kwargs):
        obj = super().__new__(cls)
        obj.__dict__= cls._shared_stat
        return obj
    

b1= Borg()
b2= Borg()
b1.x= 10
print(b2.x)