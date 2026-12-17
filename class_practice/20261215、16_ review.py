# 作業 1、2

def enter_range(message, low, high):
    while True:
        try:
            num = int(input(message))
            if low <= num <= high:
                return num
            else:
                print(f"請輸入 {low} ~ {high} 之間的數字。")
        except ValueError:
            print("請輸入整數。")

atk = enter_range("請輸入攻擊力：", 1, 999)
defense = enter_range("請輸入怪物防禦力：", 1, 999)

damage = max(atk - defense, 1)
print(f"造成 {damage} 點傷害。")
if damage >= 100:
    print(f"暴擊 !")

# 作業 3

bag = {}

def add_item(bag, name, qty):
    if name in bag:
        bag[name] += qty
    else:
        bag[name] = qty
    return True

def use_item(bag, name, qty):
    if name not in bag or bag[name] < qty:
        return False
    else:
        bag[name] -= qty
        if bag[name] == 0:
            del bag[name]
        return True

def show_bag(bag):
    for name, qty in bag.items():
        print(f"{name} x{qty}")
    if not bag:
        print("背包是空的。")

# 作業 4

class Monster:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def take_damage(self, dmg):
        if self.hp > 0:
            self.hp = max(self.hp - dmg, 0)
            print(f"{self.name}受到 {dmg} 點傷害，剩餘 hp {self.hp}。")
            return self.hp == 0
        else:
            return True

class Boss(Monster):
    def __init__(self, name, hp, shield):
        super().__init__(name, hp)
        self.shield = shield

    def take_damage(self, dmg):
        dmg = max(dmg - self.shield, 0)
        return super().take_damage(dmg)

# 作業 5

import json
import os

if os.path.exists("save.json"):
    with open ("save.json", "r", encoding = "UTF-8") as f:
        player = json.load(f)
        new_bag = {}
        for key, qty in player["bag"].items():
            new_bag[int(key)] = qty
        player["bag"] = new_bag            
        print(f"歡迎回來，{player["name"]}，金幣 {player["gold"]}。")
else:
    player = {"name": "小明", "gold": 300, "bag": {1: 2, 3: 1}}
    print("新遊戲開始。")

player["gold"] += 100

with open("save.json", "w", encoding = "UTF-8") as f:
    json.dump(player, f, ensure_ascii = False)

print(player["bag"])

# 作業 6
import sqlite3

conn = sqlite3.connect("monster.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS monster (monster_id INTEGER PRIMARY KEY, name TEXT, hp INTEGER)")

monsters = [
    (1, '史萊姆', 30),
    (2, '哥布林', 80),
    (3, '骷髏兵', 150),
    (4, '巨龍', 2000),
]

for monster_id, name, hp in monsters:
    try:
        cur.execute("INSERT INTO monster (monster_id, name, hp) VALUES (?, ?, ?)", (monster_id, name, hp))
        print(f"{name}已建好。")
    except sqlite3.IntegrityError:
        print(f"{name}已存在。")

conn.commit()

while True:
    try:
        monster_hp = int(input("請輸入 hp 值："))
        if monster_hp <= 0:
            print("請輸入大於 0 的整數。")
        else:
            break
    except ValueError: 
        print("請輸入數字。")

cur.execute("SELECT * FROM monster WHERE hp > ?", (monster_hp,))
rows = cur.fetchall()
if not rows:
    print("沒有比這更強的怪物。")
else:
    for monster_id, name, hp in rows:
        print(f"{name}(HP {hp})。")

conn.close()

# 作業 7

import sqlite3
import os
import json

class Player:
    def __init__(self, name):
        self.name = name
        self.gold = 500
        self.bag = {}

    def buy(self, item_id, price):
        if self.gold < price or price < 0 :
            return False
        else:
            self.gold -= price
            if item_id in self.bag:
                self.bag[item_id] += 1
            else:
                self.bag[item_id] = 1 
            return True

def enter_range(message, low, high):
    while True:
        try:
            num = int(input(message))
            if low <= num <= high:
                return num
            else:
                print(f"請輸入 {low} ~ {high} 之間的數字。")
        except ValueError:
            print("請輸入整數。")

conn = sqlite3.connect("game.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS item (item_id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")

items = [
    (1, '回復藥水', 50),
    (2, '鐵劍', 300),
    (3, '盾牌', 200),
    (4, '弓', 400),
    (5, '魔法書', 800),
]
for item_id, name, price in items:
    try:
        cur.execute("INSERT INTO item (item_id, name, price) VALUES (?, ?, ?)", (item_id, name, price))
        print(f"{name}已建立。")
    except sqlite3.IntegrityError:
        print(f"{name}已存在。")
conn.commit()

if os.path.exists("player.json"):
    with open("player.json", "r", encoding = "UTF-8") as f:
        data = json.load(f)
        a = Player(data["name"])
        a.gold = data["gold"]
        for item_id, qty in data["bag"].items():
            a.bag[int(item_id)] = qty            
else:
    a = Player("小明")

while True:
    num = enter_range("請輸入選單編號：\n1 商品列表\n2 購買\n3 查看背包\n4 離開\n", 1, 4)
    if num == 1:
        cur.execute("SELECT * FROM item")
        rows = cur.fetchall()
        for item_id, name, price in rows:
            print(f"{item_id}：{name}（{price}元）")
    elif num == 2:
        search_id = enter_range("請輸入道具 ID：", 1, 999)
        cur.execute("SELECT * FROM item WHERE item_id = ?", (search_id,))
        rows = cur.fetchall()
        if not rows:
            print("沒有這個道具。")
        else:
            for item_id, name, price in rows:
                if not a.buy(item_id, price):
                    print(f"金幣不足，{name}需要 {price} 金幣。")
                else:
                    print(f"購買{name}成功，剩餘金幣：{a.gold}。")
    elif num == 3:
        for search_id, qty in a.bag.items():
            cur.execute("SELECT name FROM item WHERE item_id = ?", (search_id,))
            rows = cur.fetchall()
            print(f"{rows[0][0]} x{qty}")
    elif num == 4:
        conn.close()
        data = {"name": a.name, "gold": a.gold, "bag": a.bag}
        with open("player.json", "w", encoding = "UTF-8") as f:
            json.dump(data, f, ensure_ascii = False)
        break

"""
list
    .append() : 新增
    .remove() : 移除，只會刪掉第一個符合的值
    .insert(位置, 值) : 插入
    .pop(位置) : 刪掉並回傳對應的值，不填位置預設刪最後一個
    .clear() : 清空

dict
    del dict[key] : 移除   
    .pop(key) : 刪掉並回傳對應的值
    .clear() : 清空 

"""