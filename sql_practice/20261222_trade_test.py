import sqlite3

conn = sqlite3.connect("trade.db")
cur = conn.cursor()

try:
    cur.execute("UPDATE player SET gold = gold - 200 WHERE player_id = 1")
    cur.execute("INSERT INTO bag (bag_id, player_id, item_id) VALUES (2, 1, 3)")
    conn.commit()
except sqlite3.IntegrityError:
    conn.rollback()
    print("購買失敗")

# 完整的一件事做完才 commit，中途失敗就 rollback。