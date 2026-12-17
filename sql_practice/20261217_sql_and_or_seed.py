import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS item (
    item_id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    is_deleted INTEGER DEFAULT 0
)""")

items = [
    (1, "藥水", 50),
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
conn.close()

"""
AND / OR
    1. AND : 兩個都要成立
    2. OR : 一個成立即可
    3. 若同時使用，會先算 AND，python 的先後順序為 not > and > or
    4. WHERE price BETWEEN 100 AND 400 : 包含 100 和 400 的範圍。

ORDER BY 排序
    1. SELECT * FROM item ORDER BY price : 按照價格由小到大排序，ASC
    2. SELECT * FROM item ORDER BY price DESC : 按照價格由大到小排序

LIMIT 只取前 N 筆 
    1. SELECT * FROM monster ORDER BY hp DESC LIMIT 3 : 按照血量由大到小排序，並只取前三筆。

語法排序 : SELECT → FROM → WHERE → ORDER BY → LIMIT

is_deleted INTEGER DEFAULT 0 : DEFAULT 0 為預設值 0，SQL 內 0 = 否、1 = 是。


"""