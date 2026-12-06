#2026/12/05
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = min(self.balance + amount, 999999999)
        return self.balance

    def withdraw(self, amount):
        if self.balance < amount:
            return False
        self.balance = self.balance - amount
        return True

class SavingsAccount(Account):
    def __init__(self, name, balance, rate):
        super().__init__(name, balance)
        self.rate = rate

    def add_interest(self):
        self.balance = self.balance * ( 1 + self.rate )
        return self.balance

class CreditAccount(Account):
    def __init__(self, name, balance, limit):
        super().__init__(name, balance)
        self.limit = limit

    def withdraw(self, amount):
        after = self.balance - amount
        if after < -self.limit:
            return False
        self.balance = after
        return True

c = CreditAccount("小美", 100, 500)
print(c.withdraw(500))     # True，餘額 -400
print(c.withdraw(200))     # False（會到 -600，超過 -500）
print(c.balance)           # -400
print(c.withdraw(100))     # True，餘額剛好 -500