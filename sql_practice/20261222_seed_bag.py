import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS purchase(
    purchase_id INTEGER PRIMARY KEY, 
    player TEXT, 
    item TEXT, 
    price INTEGER)""")

cur.execute("""CREATE TABLE IF NOT EXISTS item (
    item_id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    is_deleted INTEGER DEFAULT 0
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS player (
    player_id INTEGER PRIMARY KEY,
    name TEXT
)""")

cur.execute("""CREATE TABLE IF NOT EXISTS bag (
    bag_id INTEGER PRIMARY KEY,
    player_id INTEGER,
    item_id INTEGER
)""")

players = [(1, 'A'), (2, 'B')]
bags = [(1, 1, 1), (2, 1, 2), (3, 2, 1), (4, 1, 1)]

for player_id, name in players:
    try:
        cur.execute("INSERT INTO player (player_id, name) VALUES (?, ?)", (player_id, name))
    except sqlite3.IntegrityError:
        pass

for bag_id, player_id, item_id in bags:
    try:
        cur.execute("INSERT INTO bag (bag_id, player_id, item_id) VALUES (?, ?, ?)", (bag_id, player_id, item_id))
    except sqlite3.IntegrityError:
        pass

conn.commit()

cur.execute("SELECT * FROM player")
rows = cur.fetchall()
print(rows)
cur.execute("SELECT * FROM bag")
rows = cur.fetchall()
print(rows)

conn.close()