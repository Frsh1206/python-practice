import sqlite3

conn = sqlite3.connect("trade.db")
cur = conn.cursor()

def enter_num(message):
    while True:
        try:
            num = int(input(message))
            if num <= 0:
                print("請輸入正數。")
            else:
                return num
        except ValueError:
            print("請輸入數字。")

def buy():
    # 玩家 ID 查詢及處理
    player_id = enter_num("請輸入玩家 ID：")
    cur.execute("SELECT gold FROM player WHERE player_id = ?", (player_id,))
    row = cur.fetchone()
    if not row:
        print("沒有這個玩家。")
        return False
    else:
        player_gold = row[0]

    # 道具 ID 查詢及處理
    item_id = enter_num("請輸入道具 ID：")
    cur.execute("SELECT name, price FROM item WHERE item_id = ?", (item_id,))
    row = cur.fetchone()
    if not row:
        print("沒有這個道具。")
        return False
    else:
        item_name = row[0]
        item_price = row[1]

    # 實際交易
    if player_gold < item_price:
        print(f"金幣不足，{item_name}需要 {item_price} 金幣。")
        return False
    else:
        try:
            cur.execute("UPDATE player SET gold = gold - ? WHERE player_id = ?", (item_price, player_id))
            cur.execute("INSERT INTO bag (player_id, item_id) VALUES (?, ?)", (player_id, item_id))
            conn.commit()
        except sqlite3.Error:
            conn.rollback()
            print("交易失敗。")
            return False

        cur.execute("SELECT item.name FROM bag JOIN item ON bag.item_id = item.item_id WHERE player_id = ?", (player_id,))
        rows = cur.fetchall()
        items = []
        for (name,) in rows:
            items.append(name)
        bag_items = "、".join(items)
        print(f"購買{item_name}成功，剩餘 {player_gold - item_price} 金幣。背包：{bag_items}")
        return True

buy()
conn.close()