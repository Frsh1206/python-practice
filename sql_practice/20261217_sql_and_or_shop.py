import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

def enter_menu(message):
    while True:
        try:
            num = int(input(message))
            if num in [0, 1, 2, 3]:
                return num
            else:
                print("請輸入正確編號。")
        except ValueError:
            print("請輸入數字。")

def enter_id(message):
    while True:
        try:
            num = int(input(message))
            if num > 0:
                return num
            else:
                print("請輸入正數。")
        except ValueError:
            print("請輸入數字。")

while True:
    num = enter_menu("1. 商店列表（價格由低到高）\n2. 最貴的 3 個道具\n3. 下架道具\n0. 離開\n")
    if num == 1:
        cur.execute("SELECT name FROM item WHERE is_deleted = 0 ORDER BY price")
        rows = cur.fetchall()
        for name in rows:
            print(f"{name[0]}")
    elif num == 2:
        cur.execute("SELECT name FROM item WHERE is_deleted = 0 ORDER BY price DESC LIMIT 3")
        rows = cur.fetchall()
        for name in rows:
            print(f"{name[0]}")
    elif num == 3:
        del_id = enter_id("請輸入道具 ID：")
        cur.execute("SELECT * FROM item WHERE item_id = ? AND is_deleted = 0", (del_id,))
        rows = cur.fetchall()
        if not rows:
            print("沒有這個道具。")
        else:
            for item_id, name, price, is_deleted in rows:
                check = input(f"是否確認刪除{name}(y/n)？")
                if check == "y":
                    cur.execute("UPDATE item SET is_deleted = 1 WHERE item_id = ?", (del_id,))
                    conn.commit()
                    print(f"{name}已下架。")
                else:
                    print("已取消操作。")
    elif num == 0:
        conn.close()
        break