class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount < 0:
            print("Amount can't be negative")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount < 0:
            print("Amount can't be negative")
            return
        if amount > self.balance:
            print("Insufficient funds")
            return
        self.balance -= amount

    def __str__(self):
        return f"{self.owner}'s amount: {self.balance}"


acc = BankAccount("John", 100)
acc.withdraw(1000)
print(acc.balance)