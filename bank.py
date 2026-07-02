import json
from accounts.bank_account import BankAccount
from accounts.savings_account import SavingsAccount
from accounts.checking_account import CheckingAccount

class Bank:
    """Manages all bank accounts and handles system operations like save/load."""
    def __init__(self):
        self.accounts = {}

    @classmethod
    def create_empty(cls):
        return cls()

    @classmethod
    def stats(cls):
        return (
         f"Bank: {BankAccount.bank_name}\n"
         f"Accounts: {BankAccount.total_accounts}\n"
         f"Interest: {BankAccount.interest_rate}%"
         )

    def add_account(self, acc):
        self.accounts[acc.account_id] = acc

    def show_accounts(self):
        if not self.accounts:
            print("No accounts")
            return

        for a in self.accounts.values():
            print(a)

    def total_money(self):
        return sum(a.balance for a in self.accounts.values())

    def transfer(self, id1, id2, amount):
        if id1 in self.accounts and id2 in self.accounts:
             self.accounts[id1].transfer(self.accounts[id2], amount)
        else:
            print("Invalid accounts")
    

    def save(self):
        data = []
        for a in self.accounts.values():
            data.append({
                "owner": a.owner,
                "id": a.account_id,
                "balance": a.balance,
                "type": type(a).__name__
            })
        with open("data/bank.json", "w") as f:
            json.dump(data, f)

    def load(self):
        try:
            with open("data/bank.json", "r") as f:
                data = json.load(f)

            for i in data:
                if i["type"] == "SavingsAccount":
                    acc = SavingsAccount(i["owner"], i["id"], i["balance"])
                else:
                    acc = CheckingAccount(i["owner"], i["id"], i["balance"])

                self.add_account(acc)
        except FileNotFoundError:
            print("File not found")
