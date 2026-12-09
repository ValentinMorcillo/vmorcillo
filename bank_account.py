


class BankAccount:

    def __init__(self, owner, balance=0.0):
        self._owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit needs to be positive")
        self._balance += amount

    def withdraw(self, amount):
        # BUG: Does not check for negative amounts!
        if amount > self._balance:
            raise ValueError("Not enough money")
        self._balance -= amount

    def get_balance(self):
        return self._balance