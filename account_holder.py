class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance
a1 = BankAccount("jithu", 25000)
a2 = BankAccount("sai", 20000)
print(a1.account_holder)
print(a1.balance)
print(a2.account_holder)
print(a2.balance)