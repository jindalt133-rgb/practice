# class Descriptor:
#     def __get__(self,instance,owner):
#         print("__get__ is called")
#         return "value from descriptor"
    

# class A:
#     x= Descriptor()
#     def __init__(self):
#         self.y =100
#     def __getattribute__(self, name):
#         print(f"__getattribute__ is called for {name}")
#         return super().__getattribute__(name)
#     def __getattr__(self,name):
#         print(f" __getattr__ called for: {name}")
#         return f"{name} not found"
    
# a = A()

# print("\n--- Access descriptor attribute ---")
# print(a.x)

# print("\n--- Access normal attribute ---")
# print(a.y)

# print("\n--- Access missing attribute ---")
# print(a.z)






# 🔹 Descriptor (for validation + control)
class Field:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        print(f"[DESCRIPTOR] Getting {self.name}")
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        print(f"[DESCRIPTOR] Setting {self.name} = {value}")
        if value is None:
            raise ValueError(f"{self.name} cannot be None")
        setattr(instance, self.name, value)


# 🔹 Main class using all 3
class TestData:
    username = Field()
    password = Field()

    def __init__(self, username, password):
        self.username = username
        self.password = password

    # 🔹 Intercept ALL access
    def __getattribute__(self, name):
        print(f"[LOG] Accessing: {name}")
        return super().__getattribute__(name)

    # 🔹 Handle missing attributes
    def __getattr__(self, name):
        print(f"[FALLBACK] {name} not found")
        return f"{name} is missing"


# 🔥 Usage
data = TestData("admin", "1234")

print("\n--- Access existing attribute ---")
print(data.username)

print("\n--- Access missing attribute ---")
print(data.email)
