#2026/12/02、03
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

def enter_count(message): # 使用 while True 直到問出整數為止。
    while True:
        try:
            num = int(input(message))
            if num <= 0:
                print("請重新輸入。") # 寫 return False 會在這裡結束，無法迴圈。
            else: # 不寫 else 的話會直接回傳 amount 結束。
                return num # 如果不回傳，結果都會是 None。
                # 迴圈直到這裡才會結束。
        except ValueError:
            print("請重新輸入。")  

a = Account("小明", 0)

while True: 
    num = enter_count("1 存款\n2 取款\n3 查看餘額\n4 結束\n請選擇要執行的動作：")
    if num == 1:
        amount = enter_count("請輸入存入金額：")
        a.deposit(amount)
        print(f"已存入{amount} 元。")
    elif num == 2:
        amount = enter_count("請輸入取出金額：")
        if a.withdraw(amount):
            print(f"已取出{amount} 元。")
        else:
            print(f"餘額不足。")
    elif num == 3:
        print(f"當前餘額：{a.balance}")
    elif num == 4:
        break