import sqlite3
import csv

conn = sqlite3.connect("item_import.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS item (
    item_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL CHECK(price >= 0),
    stock INTEGER NOT NULL CHECK(stock >= 0))""")

with open("items.csv", encoding="utf-8-sig") as f:
    items = []
    seen_id = []
    line = 1
    error = 0
    for row in csv.DictReader(f):
        line += 1
        try:
            item_id = int(row["item_id"])
            name = row["name"].strip()
            price = int(row["price"])
            stock = int(row["stock"])
            if item_id in seen_id:
                error += 1
                print(f"第 {line} 列 (ID : {row["item_id"]}) 錯誤 : ID 重複。")
            elif name == "":
                error += 1
                print(f"第 {line} 列 (ID : {item_id}) 錯誤 : 名稱空白。")
            elif price < 0:
                error += 1
                print(f"第 {line} 列 (ID : {item_id}) 錯誤 : 價格不得為負數。")
            elif stock < 0:
                error += 1
                print(f"第 {line} 列 (ID : {item_id}) 錯誤 : 庫存不得為負數。")
            else:
                items.append((item_id, name, price, stock))
            seen_id.append(item_id)
        except (ValueError, TypeError): # name 以外的欄位整格缺少（None），int() 會報 TypeError。
            error += 1
            print(f"第 {line} 列 (ID : {row["item_id"]}) 錯誤 : 欄位不得為空或非數字。")

if error > 0:
    print(f"錯誤 {error} 個，未匯入任何資料。")
elif not items:
    print("沒有資料，未匯入。")
else:
    try:
        cur.execute("DELETE FROM item")
        for item_id, name, price, stock in items:
            cur.execute("INSERT INTO item (item_id, name, price, stock) VALUES (?, ?, ?, ?)", (item_id, name, price, stock))
        conn.commit()
    except sqlite3.Error as e: # as e 將錯誤原因存起來。
        conn.rollback()
        print(f"存入失敗 : {e}")
    else: # 寫 else 而非寫在 commit 前面是因為執行的動作不影響是否存入，單純印訊息而已。
        cur.execute("SELECT COUNT(*) FROM item")
        row = cur.fetchone()
        print(f"匯入成功，共 {row[0]} 筆。")


conn.close()

"""
1. CRUD : 增刪查改，對資料做的四種基本動作，Create、Read、Update、Delete。
2. ETL : ETL，Extract、Transform、Load，擷取、轉換、載入。
3. 交易（Transaction） : 全部成功或全都不算。
4. 約束 : 資料庫拒收不合規則的資料。
5. 冪等性 : 做一次和做很多次，結果一樣。
6. 檢查 : try 必須放在 for 裡面，這樣才會每一個迴圈跑一次 try，如果放在外面，一個迴圈錯就直接停止迴圈了，後續資料都不會再被 for 吃到，因為整個程式會往 except 走。
7. 存入 : try 要放在 for 外面，這樣一個迴圈檢查到存失敗（資料錯誤），就直接停止然後 rollback 了。
8. NOT NULL : 不允許空值
9. CHECK (條件) : 限制條件，擋不住空值，例如 CHECK(price >= 0) 為 price 大於等於 0 不然報錯
10. .strip() : 去掉文字頭尾的空白。

"""