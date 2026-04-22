# Class to represent a Bank Account

class BankAccount:
    
    # Constructor to initialize account details
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        elif amount <= 0:
            print("Invalid withdrawal amount")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    # Method to display account details
    def display(self):
        print("\nAccount Holder:", self.name)
        print("Current Balance:", self.balance)


# -------------------------------
# Using the class
# -------------------------------
acc1 = BankAccount("John", 1000)

acc1.display()
acc1.deposit(500)
acc1.withdraw(300)
acc1.display()