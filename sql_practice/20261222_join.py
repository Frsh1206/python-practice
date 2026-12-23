import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

# 每格背包的 bag_id、道具名字、價格
cur.execute("""
    SELECT bag.bag_id, item.name, item.price
    FROM bag
    JOIN item ON bag.item_id = item.item_id
    ORDER BY bag.bag_id
""")
rows = cur.fetchall()
print(rows)

# 玩家 1 的道具名字
cur.execute("""
    SELECT bag.player_id, item.item_id, item.name
    FROM bag
    JOIN item ON bag.item_id = item.item_id
    WHERE bag.player_id = 1
    ORDER BY bag.bag_id
""")
rows = cur.fetchall()
print(rows)

# 哪幾格背包裝的是藥水（列出 bag_id）
cur.execute("""
    SELECT bag.bag_id, item.item_id
    FROM bag
    JOIN item ON bag.item_id = item.item_id
    WHERE item.name = '藥水'
    ORDER BY bag.bag_id
""")
rows = cur.fetchall()
print(rows)

# 玩家 1 的背包總價值
cur.execute("""
    SELECT SUM(item.price)
    FROM bag
    JOIN item ON bag.item_id = item.item_id
    WHERE bag.player_id = 1
""")
rows = cur.fetchall()
print(rows[0][0])

# 每位玩家（顯示名字）各有幾個道具
cur.execute("""
    SELECT player.name, count(*)
    FROM bag
    JOIN player ON bag.player_id = player.player_id
    GROUP BY bag.player_id
""")
rows = cur.fetchall()
print(rows)

# 每格背包：bag_id、玩家名字、道具名字
cur.execute("""
    SELECT bag.bag_id, player.name, item.name
    FROM bag
    JOIN player ON bag.player_id = player.player_id
    JOIN item ON bag.item_id = item.item_id
    ORDER BY bag.bag_id
""")
rows = cur.fetchall()
print(rows)

# 擁有鐵劍？（用道具名字查）
cur.execute("""
    SELECT player.name
    FROM bag
    JOIN player ON bag.player_id = player.player_id
    JOIN item ON bag.item_id = item.item_id
    WHERE item.name = '鐵劍'
""")
rows = cur.fetchall()
print(rows)

# 每位玩家的背包總價值，高到低
cur.execute("""
    SELECT player.name, SUM(item.price)
    FROM bag
    JOIN player ON bag.player_id = player.player_id
    JOIN item ON bag.item_id = item.item_id
    GROUP BY bag.player_id
    ORDER BY SUM(item.price) DESC
""")
rows = cur.fetchall()
print(rows)

conn.close()


"""
JOIN
    SELECT bag.bag_id, item.name
    FROM bag
    JOIN item ON bag.item_id = item.item_id

順序：SELECT → FROM → JOIN ON → WHERE → GROUP BY → ORDER BY → LIMIT

"""