"""A bank account that lets you deposit, withdraw and see your bvalance"""


class BankAccount:
    """A bank account that lets you deposit, withdraw and see your bvalance"""

    def __init__(self, owner, balance=0.0):
        self._owner = owner
        self._balance = balance

    def deposit(self, amount):
        """Add positive amount to the balance"""
        if amount <= 0:
            raise ValueError("Deposit needs to be positive")
        self._balance += amount

    def withdraw(self, amount):
        """Take a positive amount of money out of the balance"""
        #Bug is now fixed
        if amount <= 0:
            raise ValueError("Withdrawal needs to be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    def get_balance(self):
        """Return current balance"""
        return self._balance