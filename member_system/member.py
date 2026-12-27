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
                print("請輸入 0 以上的整數。")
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
        print("該 Email 已被註冊。")
    else:
        print("註冊成功。")

# 查詢會員列表。
def show_members():
    cur.execute("SELECT member_id, name, email FROM member WHERE is_deleted = 0 ORDER BY member_id")
    rows = cur.fetchall()
    if not rows:
        print("目前沒有會員。")
        return
    for member_id, name, email in rows:
        print(f"{member_id}. {name} / {email}")

# 修改資料（電子郵件）。
def update_email():
    member_id = enter_num("請輸入會員 ID：")
    new_email = input("請輸入新的 Email：").strip()
    if new_email == "":
        print("Email 不得為空。")
        return
    cur.execute("""SELECT member_id, email FROM member
        WHERE member_id = ? AND is_deleted = 0""", (member_id,))
    row = cur.fetchone()
    if not row:
        print("查無此會員。")
        return    
    try:
        cur.execute("""UPDATE member SET email = ?
        WHERE member_id = ? AND is_deleted = 0""", (new_email, member_id))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
        print("Email 已被註冊。")
    else:
        print("修改成功。")

# 停用會員（軟刪除）。
def deactivate_member():
    member_id = enter_num("請輸入會員 ID：")
    cur.execute("SELECT member_id FROM member WHERE member_id = ? AND is_deleted = 0", (member_id,))
    row = cur.fetchone()
    if not row:
        print("查無此會員。")
        return
    try:
        cur.execute("UPDATE member SET is_deleted = 1 WHERE member_id = ? AND is_deleted = 0", (member_id,))
        conn.commit()
    # ID 不會有重複狀況，因此改為 sqlite3.Error as e 儲存 Error 後印出。
    # 會反約束的情況接 IntegrityError。
    except sqlite3.Error as e:
        conn.rollback()
        print(f"停用失敗：{e}")
    else:
        print("停用成功。")


# 功能選單。
while True:
    menu = enter_num("請輸入選單編號：\n1. 新增會員\n2. 會員列表\n3. 修改 Email\n4. 停用會員\n0. 離開\n")
    if menu == 1:        
        add_member()
    elif menu == 2:
        show_members()
    elif menu == 3:
        update_email()
    elif menu == 4:
        deactivate_member()
    elif menu == 0:
        conn.close()
        break
    else:
        print("請輸入 0 ~ 4。")