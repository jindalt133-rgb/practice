# Product
class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None

    def __str__(self):
        return f"Computer(cpu={self.cpu}, ram={self.ram}, storage={self.storage})"

# Abstract Builder
class ComputerBuilder:
    def set_cpu(self, cpu):
        self.cpu = cpu
        return self  # Fluent interface

    def set_ram(self, ram):
        self.ram = ram
        return self

    def set_storage(self, storage):
        self.storage = storage
        return self

    def build(self):
        computer = Computer()
        computer.cpu = self.cpu
        computer.ram = self.ram
        computer.storage = self.storage
        return computer

# Factory to get the right builder
class ComputerBuilderFactory:
    @staticmethod
    def get_builder(computer_type):
        builder = ComputerBuilder()
        if computer_type == "gaming":
            return builder.set_cpu("Intel i9").set_ram("32GB").set_storage("1TB SSD")
        elif computer_type == "office":
            return builder.set_cpu("Intel i5").set_ram("16GB").set_storage("512GB SSD")
        else:
            raise ValueError("Unknown computer type")

# Usage
if __name__ == "__main__":
    # Factory se builder lo, fluent interface se object banao
    builder = ComputerBuilderFactory.get_builder("gaming")
    computer = builder.build()
    print("Your computer:", computer)

    # Custom build bhi kar sakte ho
    custom_builder = ComputerBuilder().set_cpu("AMD Ryzen 7").set_ram("64GB").set_storage("2TB SSD")
    custom_computer = custom_builder.build()
    print("Custom computer:", custom_computer)