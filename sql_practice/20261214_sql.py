import sqlite3

conn = sqlite3.connect("game.db")
cur = conn.cursor()
print("game.db 已建立，cursor 已準備好。")

cur.execute("CREATE TABLE IF NOT EXISTS item(item_id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")
print("表跟欄位已建好。")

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
        print(f"{name}已建好。")
    except sqlite3.IntegrityError:
        print(f"{name}已存在。")

conn.commit()
print("已存檔。")

cur.execute("SELECT * FROM item")
rows = cur.fetchall()
for item_id, name, price in rows:
    print(f"{item_id}:{name}({price}元)")

conn.close()
print("已關閉。")

"""
SQL
    1. INSERT OR IGNORE INTO : 若主鍵已存在則忽略。
    2. sqlite3.IntegrityError : INSERT 時若有重複的值會報錯。
    3. SQL 放變數用 ? 不要用 f-string。f-string 會把玩家輸入直接接進 SQL 指令裡，資料庫分不出「哪些是指令、哪些是資料」。
    4. WHERE 只需要符合下列條件的物件。
    5. SQL 內的等於只需要一個 = 符號。
"""