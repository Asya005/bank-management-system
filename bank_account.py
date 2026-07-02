class BankAccount:
    total_accounts = 0
    bank_name = "ABank"
    interest_rate = 10

    @staticmethod
    def valid_amount(amount):
        return amount > 0

    @classmethod
    def change_interest(cls, rate):
        cls.interest_rate = rate

    def __init__(self, owner, account_id, balance=0):
        if balance < 0:
            raise ValueError("Invalid balance")

        self.__owner = owner
        self.__account_id = account_id
        self._balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @property
    def owner(self):
        return self.__owner

    @property
    def account_id(self):
        return self.__account_id

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if not self.valid_amount(amount):
            print("Invalid amount")
            return
        self._balance += amount
        self.history.append(f"Deposit {amount}")

    def withdraw(self, amount):
        if not self.valid_amount(amount):
            print("Invalid amount")
            return

        if amount <= self._balance:
            self._balance -= amount
            self.history.append(f"Withdraw {amount}")
        else:
            print("Not enough money")

    def transfer(self, other, amount):
        if not self.valid_amount(amount):
            print("Invalid amount")
            return

        if amount > self._balance:
            print("Not enough money")
            return

        self.withdraw(amount)
        other.deposit(amount)

        self.history.append(
            f"Transfer {amount} to {other.account_id}"
        )

    def check_balance(self):
        return self._balance

    def __str__(self):
        return f"{self.owner} | {self.account_id} | {self.balance}"

    def __repr__(self):
        return self.__str__()
