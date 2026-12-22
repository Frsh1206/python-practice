import sqlite3

conn = sqlite3.connect("game.db")
cur = conn.cursor()

while True:
    try:
        budget = int(input("請輸入預算："))
        if budget <= 0:
            print("請輸入大於 0 的整數。")
        else:
            break
    except ValueError:
        print("請輸入數字。")

cur.execute("SELECT * FROM item WHERE price <= ?", (budget,))
rows = cur.fetchall()
if not rows:
    print("預算不足，沒有買得起的道具。")
else:
    for item_id, name, price in rows:
        print(f"{name}({price}元)。")

conn.close()
print("已關閉。")