from .bank_account import BankAccount

"""Savings account that earns interest"""

class SavingsAccount(BankAccount):
    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.deposit(interest)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money")
            return
        super().withdraw(amount)
