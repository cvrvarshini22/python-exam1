class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance")

    def check_balance(self):
        return self.balance

    def account_info(self):
        return f"Account Holder: {self.account_holder}, Balance: {self.balance}"

account = BankAccount("Divya", 1000)
account.deposit(800)
account.withdraw(100)
print(account.check_balance())
print(account.account_info())
