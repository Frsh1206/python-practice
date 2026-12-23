import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

# 每格背包：bag_id、玩家名字、道具名字，依 bag_id 排序。
cur.execute("""
    SELECT bag.bag_id, player.name, item.name
    FROM bag
    JOIN player ON bag.player_id = player.player_id
    JOIN item ON bag.item_id = item.item_id
    ORDER BY bag.bag_id""")
rows = cur.fetchall()
print(rows)

# 每位玩家（顯示名字）各有幾瓶藥水，多到少。
cur.execute("""
    SELECT player.name, count(*)
    FROM bag
    JOIN player ON bag.player_id = player.player_id
    JOIN item ON bag.item_id = item.item_id
    WHERE item.name = '藥水'
    GROUP BY bag.player_id
    ORDER BY COUNT(*) DESC
""")
rows = cur.fetchall()
print(rows)

conn.close()