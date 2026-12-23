import csv

with open("monsters.csv", encoding = "utf-8-sig") as f:
    total = 0
    for row in csv.DictReader(f):
        print(f"{row["monster_id"]} : {row["name"]} ( HP {row["hp"]} / 經驗 {row["exp"]} )")
        hp = int(row["hp"])
        total += hp
    print(f"HP 總和 : {total}")

with open("monsters_bad.csv", encoding = "utf-8-sig") as f:
    line = 1
    for row in csv.DictReader(f):
        line += 1
        try:
            monster_id = int(row["monster_id"])
            name = row["name"]
            hp = int(row["hp"])
            exp = int(row["exp"])
            print(f"{monster_id} : {name} ( HP {hp} / 經驗 {exp} )")
        except ValueError:
            print(f"第 {line} 列錯誤 : 有欄位不是數字。")

with open("monsters_bad.csv", encoding = "utf-8-sig") as f:
    line = 1
    for row in csv.DictReader(f):
        line += 1
        try:
            monster_id = int(row["monster_id"])
            name = row["name"]
            hp = int(row["hp"])
            exp = int(row["exp"])
            if name == "":
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : 名字空白。")
            elif hp <= 0:
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : HP 必須大於 0。")
            else:
                print(f"{monster_id} : {name} ( HP {hp} / 經驗 {exp} )")
        except ValueError:
            print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : 有欄位不是數字。")

with open("monsters_bad.csv", encoding = "utf-8-sig") as f:
    line = 1 # 變數建立在外面才不會被 for 清空或混亂。
    seen_ids = [] 
    for row in csv.DictReader(f):
        line += 1
        try:
            monster_id = int(row["monster_id"])
            name = row["name"]
            hp = int(row["hp"])
            exp = int(row["exp"])
            if monster_id in seen_ids: # 檢查是否 ID 重複。
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : ID 重複。")
            elif name == "":
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : 名字空白。")
            elif hp <= 0:
                print(f"第 {line} 列 (ID : {monster_id}) 錯誤 : HP 必須大於 0。")
            else:
                seen_ids.append(monster_id) # 若上方條件都通過代表該怪物欄位無異常，此時新增該怪物欄位進去。
                print(f"{monster_id} : {name} ( HP {hp} / 經驗 {exp} )")

        except ValueError:
            print(f"第 {line} 列 (ID : {row['monster_id']}) 錯誤 : 有欄位不是數字。")
    



#monster_id,name,hp,exp
"""
1. utf-8-sig 也可以讀 UTF-8。
2. csv.DictReader(f) : 每一列變成一個 dict，用第一列當 key

"""