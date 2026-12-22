import sqlite3

conn = sqlite3.connect("trade.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS player (player_id INTEGER PRIMARY KEY, name TEXT, gold INTEGER)")
cur.execute("CREATE TABLE IF NOT EXISTS item (item_id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")
cur.execute("CREATE TABLE IF NOT EXISTS bag (bag_id INTEGER PRIMARY KEY, player_id INTEGER, item_id INTEGER)")

players = [(1, 'A', 500), (2, 'B', 100)]
items = [(1, '藥水', 50), (2, '盾牌', 200), (3, '弓', 400)]
bags = [(1, 1, 1)]

for player_id, name, gold in players:
    try:
        cur.execute("INSERT INTO player (player_id, name, gold) VALUES (?, ?, ?)", (player_id, name, gold))
    except sqlite3.IntegrityError:
        pass

for item_id, name, price in items:
    try:
        cur.execute("INSERT INTO item (item_id, name, price) VALUES (?, ?, ?)", (item_id, name, price))
    except sqlite3.IntegrityError:
        pass

for bag_id, player_id, item_id in bags:
    try:
        cur.execute("INSERT INTO bag (bag_id, player_id, item_id) VALUES (?, ?, ?)", (bag_id, player_id, item_id))
    except sqlite3.IntegrityError:
        pass

conn.commit()
conn.close()

