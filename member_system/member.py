import sqlite3

# 連線或建立 db 檔。
conn = sqlite3.connect("member.db")
cur = conn.cursor()

# 建立表欄位。
cur.execute("""CREATE TABLE IF NOT EXISTS member (
    member_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    is_deleted INTEGER NOT NULL DEFAULT 0)""")

# 輸入數字，擋掉負數跟非數字。
def enter_num(message):
    while True:
        try:
            num = int(input(message))
            if num < 0:
                print("請輸入大於 0 的整數-1。")
            else:
                return num
        except ValueError:
            print("請輸入數字。")

# 新增會員。
def add_member():
    #.strip() 去頭尾空白。
    name = input("請輸入姓名：").strip()
    email = input("請輸入 Email：").strip()
    if name == "" or email == "":
        print("欄位不得空白。")
        return
    try:
        cur.execute("INSERT INTO member (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
        print("這個 Email 已經註冊過。")
    else:
        print("註冊成功。")

# 功能選單。
while True:
    menu = enter_num("請輸入選單編號：\n1. 新增會員\n2. 會員列表\n3. 修改 Email\n4. 停用會員\n0. 離開\n")
    if menu == 1:        
        add_member()
    elif menu == 2:
        print("尚未完成。")
    elif menu == 3:
        print("尚未完成。")
    elif menu == 4:
        print("尚未完成。")
    elif menu == 0:
        conn.close()
        break
    else:
        print("請輸入 0 ~ 4。")