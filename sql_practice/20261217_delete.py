import sqlite3

conn = sqlite3.connect("game.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS item (item_id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")

items = [
    (1, "回復藥水", 50),
    (2, "鐵劍", 300),
    (3, "盾牌", 200),
    (4, "弓", 400),
    (5, "魔法書", 800)
]
for item_id, name, price in items:
    try:
        cur.execute("INSERT INTO item (item_id, name, price) VALUES (?, ?, ?)", (item_id, name, price))
        print(f"{name}已建立。")
    except sqlite3.IntegrityError:
        print(f"{name}已存在。")
conn.commit()

cur.execute("SELECT * FROM item")
rows = cur.fetchall()
for item_id, name, price in rows:
    print(f"{item_id}：{name}（{price}元）")
        
def enter_num(message):
    while True:
        try:
            num = int(input(message))
            if num <= 0:
                print("請輸入大於 0 的數字。")
            else:
                return num
        except ValueError:
            print("請輸入數字。")

del_id = enter_num("請輸入預計下架的道具 ID：")
cur.execute("SELECT * FROM item WHERE item_id = ?", (del_id,))
rows = cur.fetchall()
if not rows:
    print("沒有這個道具。")
else:
    check = input(f"確定要下架{rows[0][1]}嗎？（y/n）：")
    name = rows[0][1]
    if check == "y":
        cur.execute("DELETE FROM item WHERE item_id = ?", (del_id,))
        print(f"{name}已下架。")
    else:
        print(f"已取消，{name}還在。")

conn.commit()

cur.execute("SELECT * FROM item")
rows = cur.fetchall()
for item_id, name, price in rows:
    print(f"{item_id}：{name}（{price}元）")

conn.close()

"""
DELETE：刪除，不寫 WHERE 會刪除整張表
    1. DELETE FROM item WHERE item_id = 5

新建表 CREATE TABLE ...
插入是 INSERT INTO ...
查詢是 SELECT (欄位) FROM ... (WHERE)
更新是 UPDATE ... SET (欄位) (WHERE)
刪除是 DELETE FROM ... (WHERE)
"""