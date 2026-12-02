# calculator
class calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

    def subtract(self, a, b):
        return a - b


def main():
    a = 9
    b = 4
    obj = calculator()
    print(obj.add(a, b))
    print(obj.multiply(a, b))
    print(obj.subtract(a, b))


if __name__ == "__main__":
    main()
