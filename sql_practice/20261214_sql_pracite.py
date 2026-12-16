import sqlite3

conn = sqlite3.connect("monster.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS monster (monster_id INTEGER PRIMARY KEY, name TEXT, hp INTEGER, exp INTEGER)")

monsters = [
    (1, '史萊姆', 30, 5),
    (2, '哥布林', 80, 15),
    (3, '骷髏兵', 150, 30),
    (4, '巨龍', 2000, 500),
    (2, '假哥布林', 99, 99),
]

for monster_id, name, hp, exp in monsters:
    try:
        cur.execute("INSERT INTO monster (monster_id, name, hp, exp) VALUES (?, ?, ?, ?)", (monster_id, name, hp, exp))
        print(f"{name}已建好。")
    except sqlite3.IntegrityError:
        print(f"{name}已存在。")

conn.commit()

cur.execute("SELECT * FROM monster")
rows = cur.fetchall()
for monster_id, name, hp, exp in rows:
    print(f"{monster_id} : {name} (HP: {hp} / 經驗 : {exp})")

monster_name = input("請輸入怪物名稱：")
cur.execute("SELECT * FROM monster WHERE name = ?", (monster_name,))
rows = cur.fetchall()
if not rows:
    print("圖鑑裡沒有這隻怪物。")
else:
    for monster_id, name, hp, exp in rows:
        print(f"{name} : HP {hp}, 擊倒可得 {exp} 經驗。")

conn.close()

conn = sqlite3.connect("game.db")
cur = conn.cursor()

player_gold = 300
while True:
    try:
        bought_id = int(input("請輸入道具編號："))
        if bought_id <= 0:
            print("請輸入大於 0 的數字。")
        else:
            break
    except ValueError:
        print("請輸入數字。")

cur.execute("SELECT * FROM item WHERE item_id = ?", (bought_id,))
rows = cur.fetchall()
if not rows:
    print("沒有這個道具。")
else:
    for item_id, name, price in rows:
        if player_gold >= price:
            player_gold -= price
            print(f"購買{name}成功，剩餘{player_gold}金幣。")
        else:
            print(f"金幣不足，{name}需要{price}金幣。")

conn.close()