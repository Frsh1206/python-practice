import json
import os

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        if self.balance + amount > 999999999:
            return False
        else:
            self.balance += amount
            return True

    def withdraw(self, amount):
        if amount <= 0 or self.balance < amount:
            return False
        else:
            self.balance -= amount
            return True

class SavingsAccount(Account):
    def __init__(self, name, balance, rate):
        super().__init__(name, balance)
        self.rate = rate

    def add_interest(self):
        self.balance *= (1 + self.rate)
        return self.balance

class CreditAccount(Account):
    def __init__(self, name, balance, limit):
        super().__init__(name, balance)
        self.limit = limit

    def withdraw(self, amount):
        if amount <= 0:
            return False
        if self.balance - amount < -self.limit:
            return False
        else:
            self.balance -= amount
            return True

def enter_num(message):
    while True:
        try:
            num = int(input(message))
            return num
        except ValueError:
            print("請重新輸入。")

if os.path.exists("account.json"):
    with open("account.json", "r", encoding = "UTF-8") as f:
        account = json.load(f)
    if account["type"] == "SavingsAccount":
        a = SavingsAccount(account["name"], account["balance"], account["rate"])
    elif account["type"] == "CreditAccount":
        a = CreditAccount(account["name"], account["balance"], account["limit"])
else:
    while True:
        num = enter_num("請問要建立哪個帳戶？\n1 儲蓄帳戶\n2 信用帳戶\n")
        if num == 1:
            name = input("請輸入名字：")
            a = SavingsAccount(name, 0, 0.05)
            break
        elif num == 2:
            name = input("請輸入名字：")
            a = CreditAccount(name, 0, 500)
            break
        else:
            print("請重新輸入。")

print(f"歡迎{a.name}。")
print(type(a).__name__)

while True:
    num = enter_num("請選擇選單編號：\n1 存款\n2 取款\n3 查看餘額\n4 離開\n")
    if num == 1:
        amount = enter_num("請輸入存款金額：")
        if a.deposit(amount):
            print(f"已存入{amount}元，當前餘額：{a.balance}。")
        else:
            print("操作失敗。")
    elif num == 2:
        amount = enter_num("請輸入取款金額：")
        if a.withdraw(amount):
            print(f"已取出{amount}元，當前餘額：{a.balance}。")
        else:
            print("操作失敗。")
    elif num == 3:
        print(f"當前餘額：{a.balance}元。")
    elif num == 4:
        if type(a).__name__ == "SavingsAccount":
            data = {"type": type(a).__name__, "name": a.name, "balance": a.balance, "rate": a.rate}
        elif type(a).__name__ == "CreditAccount":
            data = {"type": type(a).__name__, "name": a.name, "balance": a.balance, "limit": a.limit}
        
        with open("account.json", "w", encoding = "UTF-8") as f:
            json.dump(data, f, ensure_ascii = False)
        break
    else:
        print("請輸入正確編號。")