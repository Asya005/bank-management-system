from bank import Bank
from accounts.savings_account import SavingsAccount
from accounts.checking_account import CheckingAccount

"""Runs the interactive command-line interface for the banking system."""

def menu():
    bank = Bank.create_empty()

    while True:
        print("\n1 Savings")
        print("2 Checking")
        print("3 Deposit")
        print("4 Withdraw")
        print("5 Transfer")
        print("6 Balance")
        print("7 Show")
        print("8 Stats")
        print("9 Interest")
        print("10 Save")
        print("11 Load")
        print("0 Exit")

        try:
            c = input("Choose: ")

            if c == "1":
                bank.add_account(
                    SavingsAccount(input("Owner: "), input("ID: "), float(input("Balance: ")))
                )

            elif c == "2":
                bank.add_account(
                    CheckingAccount(input("Owner: "), input("ID: "), float(input("Balance: ")))
                )

            elif c == "3":
                acc = input("ID: ")
                if acc in bank.accounts:
                    bank.accounts[acc].deposit(float(input("Amount: ")))

            elif c == "4":
                acc = input("ID: ")
                if acc in bank.accounts:
                    bank.accounts[acc].withdraw(float(input("Amount: ")))

            elif c == "5":
                bank.transfer(
                    input("From: "),
                    input("To: "),
                    float(input("Amount: "))
                )

            elif c == "6":
                acc = input("ID: ")
                if acc in bank.accounts:
                    print(bank.accounts[acc].check_balance())

            elif c == "7":
                bank.show_accounts()

            elif c == "8":
                print("Total money:", bank.total_money())

            elif c == "9":
                acc = bank.accounts[input("ID: ")]
                if isinstance(acc, SavingsAccount):
                    acc.add_interest()

            elif c == "10":
                bank.save()

            elif c == "11":
                bank.load()

            elif c == "0":
                break

        except ValueError:
          print("Invalid input")
