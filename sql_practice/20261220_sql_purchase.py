import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("SELECT player, count(*) FROM purchase GROUP BY player")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT player, SUM(price) FROM purchase GROUP BY player")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT item, COUNT(*) FROM purchase GROUP BY item") # 這裡希望按照派出去的個數，由大到小排列怎麼做？
rows = cur.fetchall()
print(rows)

cur.execute("SELECT player, COUNT(*) FROM purchase WHERE item = '藥水' GROUP BY player")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT player, COUNT(*), SUM(price) FROM purchase GROUP BY player")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT item, COUNT(*) FROM purchase GROUP BY item ORDER BY COUNT(*) DESC")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT player, SUM(price) FROM purchase GROUP BY player ORDER BY SUM(price) DESC")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT player, SUM(price) FROM purchase GROUP BY player ORDER BY SUM(price) DESC LIMIT 1")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT player, SUM(price) FROM purchase WHERE item != '藥水' GROUP BY player ORDER BY SUM(price) DESC")
rows = cur.fetchall()
print(rows)

cur.execute("SELECT item, SUM(price) FROM purchase GROUP BY item ORDER BY SUM(price) DESC LIMIT 2")
rows = cur.fetchall()
print(rows)

conn.close()