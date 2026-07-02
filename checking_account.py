from .bank_account import BankAccount

"""Checking account that allows overdraft with a fixed fee."""

class CheckingAccount(BankAccount):
    fee = 200
    def withdraw(self, amount):
        if not self.valid_amount(amount):
            print("Invalid amount")
            return

        total = amount + self.fee

        if total > self._balance:
            print("Not enough money")
            return
        self._balance -= total
        self.history.append(
            f"Withdraw {amount} + fee {self.fee}"
        )
