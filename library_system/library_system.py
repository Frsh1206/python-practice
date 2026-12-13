import json
import os

class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = {}

    def borrow_book(self, book, quantity):
        if quantity <= 0 or book.stock < quantity:
            return False
        book.stock -= quantity
        if book.id in self.borrowed:
            self.borrowed[book.id] += quantity
            return True
        self.borrowed[book.id] = quantity
        return True      

    def return_book(self, book, quantity):
        if quantity <= 0:
            return False        
        if book.id not in self.borrowed or self.borrowed[book.id] < quantity:
            return False
        book.stock += quantity
        self.borrowed[book.id] -= quantity
        if self.borrowed[book.id] == 0:
            del self.borrowed[book.id]
        return True

class VIPMember(Member):
    def __init__(self, name, limit):
        super().__init__(name)
        self.limit = limit

    def borrow_book(self, book, count):
        total = sum(self.borrowed.values()) + count
        if total > self.limit:
            return False
        else:
            return super().borrow_book(book, count)        

class Book:
    def __init__(self, id, name, stock):
        self.id = id
        self.name = name
        self.stock = stock

def enter_count(message):
    while True:
        try:
            num = int(input(message))
            if num <= 0:
                print("請輸入大於 0 的整數。")
            else:
                return num
        except ValueError:
            print("請輸入整數。")

# 讀檔_會員
if os.path.exists("member.json"):
    with open("member.json", "r", encoding= "UTF-8") as f:
        member_data = json.load(f)
    a = VIPMember(member_data["name"], member_data["limit"])
    for key, qty in member_data["borrowed"].items():
            a.borrowed[int(key)] = qty
    print(f"歡迎回來，{a.name}。")
else:
    a = VIPMember("小華", 3)
    print(f"新增會員：{a.name}。")

# 讀檔_書庫
if os.path.exists("book.json"):
    with open("book.json", "r", encoding = "UTF-8") as f:
        book_data = json.load(f)
    b = Book(book_data["id"], book_data["name"], book_data["stock"])
    print(f"成功載入【{b.name}】{b.stock}本。")
else:
    b = Book(1, "日記",10)
    print(f"新增書籍：【{b.name}】{b.stock}本。")

while True:
    num = enter_count("請輸入編號：\n1 借書\n2 還書\n3 查看已借閱書籍\n4 離開\n")
    if num == 1:
        count = enter_count("請輸入借閱數量：")
        if a.borrow_book(b, count):
            print(f"【{b.name}】成功借閱{count}本。")
        else:
            print("操作失敗。")
    elif num ==2:
        count = enter_count("請輸入歸還數量：")
        if a.return_book(b, count):
            print(f"【{b.name}】成功歸還{count}本。")
        else:
            print("操作失敗。")
    elif num == 3:
        print(f"當前已借閱書籍：{a.borrowed}")
    elif num == 4:
        member_data = {"name": a.name, "limit": a.limit,"borrowed": a.borrowed}
        with open("member.json", "w", encoding = "UTF-8") as f:
            json.dump(member_data, f, ensure_ascii = False)
        book_data = {"id": b.id, "name": b.name, "stock": b.stock}
        with open("book.json", "w", encoding = "UTF-8") as f:
            json.dump(book_data, f, ensure_ascii = False)
        break
    else:
        print("請輸入正確編號。")

"""
json 只能存字串、數字、list、dict、布林值。
with open（打開檔案並選擇處理模式）- dump / load（處理資料）- 離開縮排則自動關閉檔案

1. json.dump(資料, 代號)：存 json 檔。把資料轉成 json 文字，寫進檔案。
   ensure_ascii = False：預設會把中文變成 \u5c0f\u660e 這種編碼，設 False 才保留中文。
   json.dump(data, f) 的 f 為在 code 中的代號，真正的檔案命名不是這個。

2. json.load(代號):讀 json 檔。把 json 轉回 python 可用可查看的資料。
   json.load(f)

3. with open("檔案", "模式", encoding="文字編碼") as 代號:
   with：縮排區塊結束時，自動幫你關閉檔案。
   w 模式：刪除舊內容並寫入，若檔案不存在則建立新檔案。
   a：在舊內容後面寫入。
   r：唯讀。

4. os.path.exists(檔案)：判斷檔案存在或不存在，並回傳布林值。
"""