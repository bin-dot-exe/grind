class InsufficientFunds(Exception):
    pass

class bankAccount:

    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Opening balance cannot be in the ngeatives")
        self.balance = balance

    def deposit(self, amount):
        if amount <=0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal cannot be in the negatives")
        if amount > self.balance:
            raise InsufficientFunds("Not enough money")
        self.balance -= amount

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)

