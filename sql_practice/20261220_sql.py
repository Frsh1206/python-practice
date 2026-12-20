import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM item")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT COUNT(*) FROM item WHERE is_deleted = 0")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT SUM(price) FROM item WHERE is_deleted = 0")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT MAX(price) FROM item WHERE is_deleted = 0")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT AVG(price) FROM item WHERE is_deleted = 0")
rows = cur.fetchall()
print(f"平均 {rows[0][0]} 元")

cur.execute("SELECT COUNT(*), MIN(price) FROM item WHERE is_deleted = 0")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT MAX(price), MIN(price) FROM item WHERE is_deleted = 0")
rows = cur.fetchall()
print(f"價格範圍：{rows[0][1]} ~ {rows[0][0]} 元")

cur.execute("SELECT COUNT(*), SUM(price), AVG(price) FROM item WHERE is_deleted = 0")
rows = cur.fetchall()
print(f"共 {rows[0][0]} 個道具，總價 {rows[0][1]} 元，平均 {rows[0][2]} 元。")

cur.execute("SELECT COUNT(*), SUM(price) FROM item WHERE is_deleted = 0 AND price <= 300")
rows = cur.fetchall()
print(f"300 元以下有 {rows[0][0]} 個，總價 {rows[0][1]} 元。")

conn.close()

"""
1. count(*) : COUNT(*) 數列數、COUNT(欄位)，填寫欄位則計算該欄位非空值的欄位。
   COUNT(DISTINCT 欄位) : DISTINCT 重複的只算一次。
"""