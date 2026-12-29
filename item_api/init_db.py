import sqlite3

conn = sqlite3.connect("items.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL CHECK(price>=0)
    )""")

items = [
    {"id": 1, "name": "鐵劍", "price": 350},
    {"id": 2, "name": "木弓", "price": 350},
    {"id": 3, "name": "盔甲", "price": 400}
]

for item in items:
    try:
        item_id = item["id"]
        name = item["name"]
        price = item["price"]
        cur.execute("INSERT INTO items (id, name, price) VALUES (?, ?, ?)", (item_id, name, price))
    except sqlite3.IntegrityError as e:
        print(name, "新增失敗 : ", e)
conn.commit()

cur.execute("SELECT COUNT(*) FROM items")
row = cur.fetchone()
print(row[0])

conn.close()

