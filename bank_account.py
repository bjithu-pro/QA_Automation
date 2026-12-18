class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
    def deposit(self, amount):
        self.balance = self.balance + amount
        return self.balance 
b1 = BankAccount("jithu",1000)
print(b1.deposit(1000))
print(b1.deposit(1500))