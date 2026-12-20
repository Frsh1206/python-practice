import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS purchase(
    purchase_id INTEGER PRIMARY KEY, 
    player TEXT, 
    item TEXT, 
    price INTEGER)""")

purchases = [
    (1, 'A', '藥水', 50),
    (2, 'A', '鐵劍', 300),
    (3, 'B', '藥水', 50),
    (4, 'A', '藥水', 50),
    (5, 'B', '弓', 400),
    (6, 'C', '盾牌', 200),
    (7, 'C', '藥水', 50),
    (8, 'B', '藥水', 50),
]

for purchase_id, player, item, price in purchases:
    try:
        cur.execute("INSERT INTO purchase (purchase_id, player, item, price) VALUES (?, ?, ?, ?)", (purchase_id, player, item, price))
    except sqlite3.IntegrityError:
        pass

conn.commit()
conn.close()