import csv
import sqlite3

with open("monsters.csv", encoding = "utf-8-sig") as f:
    line = 1 # 變數建立在外面才不會被 for 清空或混亂。
    error = 0
    seen_ids = [] 
    monsters = []
    for row in csv.DictReader(f):
        line += 1
        try:
            monster_id = int(row["monster_id"])
            name = row["name"]
            hp = int(row["hp"])
            exp = int(row["exp"])
            if monster_id in seen_ids: # 檢查是否 ID 重複。
                error += 1
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : ID 重複。")
            elif name == "":
                error += 1
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : 名字空白。")
            elif hp <= 0:
                error += 1
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : HP 必須大於 0。")
            else:
                seen_ids.append(monster_id) # 若上方條件都通過代表該怪物欄位無異常，此時新增該怪物欄位進去。
                monsters.append((monster_id, name, hp, exp))
                print(f"{monster_id} : {name} ( HP {hp} / 經驗 {exp} )")
        
        except ValueError:
            error += 1
            print(f"第 {line} 列 (ID : {row['monster_id']}) 錯誤 : 有欄位不是數字。")

    print(f"通過 {len(monsters)} 隻，錯誤 {error} 個。") # len 數裡面有幾個。
    print(monsters)

# 連資料庫將檔案更新進去。
conn = sqlite3.connect("monster_import.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS monster (monster_id INTEGER PRIMARY KEY, name TEXT, hp INTEGER, exp INTEGER)")
if error > 0:
    print(f"有 {error} 個錯誤，沒有匯入任何資料。")
else:
    try:
        cur.execute("DELETE FROM monster") # 先清空資料庫，否則 CSV 資料就算更新也寫不進去。
        for monster_id, name, hp, exp in monsters: # for 裡面只放 INSERT，如果放了 commit 新增一次就存一次檔，有任何錯誤無法 rollback。
            cur.execute("INSERT INTO monster (monster_id, name, hp, exp) VALUES (?, ?, ?, ?)", (monster_id, name, hp, exp))
        conn.commit()
        cur.execute("SELECT COUNT(*) FROM monster")
        row = cur.fetchone()
        print(f"成功匯入 {row[0]} 隻怪物。")
    except sqlite3.Error:
            conn.rollback()
            print("匯入失敗。")

conn.close()
