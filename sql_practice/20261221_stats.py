import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

def enter_num(message, low, high):
    while True:
        try:
            num = int(input(message))
            if low <= num <= high:
                return num
            else:
                print("請輸入正確的編號。")
        except ValueError:
            print("請輸入數字。")

while True:
    num = enter_num("""請輸入選單編號：
1. 商店概況
2. 玩家花費排行
3. 道具銷量排行
4. 查詢玩家
0. 離開\n""", 0, 4)
    if num == 1:
        cur.execute("SELECT count(*), AVG(price) FROM item WHERE is_deleted = 0")
        rows = cur.fetchall()
        print(f"上架中：{rows[0][0]} 個道具，平均價格 {rows[0][1]} 元。")
    elif num == 2:
        cur.execute("SELECT player, SUM(price) FROM purchase GROUP BY player ORDER BY SUM(price) DESC")
        rows = cur.fetchall()
        for name, sum_price in rows:
            print(f"{name} 花費 {sum_price} 元。")
    elif num == 3:
        cur.execute("SELECT item, COUNT(*) FROM purchase GROUP BY item ORDER BY COUNT(*) DESC")
        rows = cur.fetchall()
        for item_name, count in rows:
            print(f"{item_name} 賣出 {count} 個。")
    elif num == 4:
        player_name = input("請輸入玩家名字:")
        cur.execute("SELECT player, count(*), SUM(price) FROM purchase WHERE player = ? GROUP BY player", (player_name,))
        rows = cur.fetchall()
        if rows:
            print(f"{player_name}：購買 {rows[0][1]} 次，共花費 {rows[0][2]} 元。")
        else:
            print(f"{player_name} 沒有購買紀錄。")
    elif num == 0:
        conn.close()
        break
    