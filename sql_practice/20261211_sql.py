import sqlite3

conn = sqlite3.connect("library.db")
cur = conn.cursor()
print("cursor 準備好了。")

cur.execute("CREATE TABLE IF NOT EXISTS book(id INTEGER PRIMARY KEY, name TEXT)")
cur.execute("CREATE TABLE IF NOT EXISTS member(id INTEGER PRIMARY KEY, name TEXT, borrow_limit INTEGER)")
print("表格建好了。")

try:
    cur.execute("INSERT INTO book (id, name) VALUES (1, '魔戒')")
    print("書籍資料建好了。")
except sqlite3.IntegrityError:
    print("書籍資料已存在。")

try:
    cur.execute("INSERT INTO book (id, name) VALUES (2, '哈利波特')")
    print("書籍資料建好了。")
except sqlite3.IntegrityError:
    print("書籍資料已存在。")

try:
    cur.execute("INSERT INTO book (id, name) VALUES (3, '三國演義')")
    print("書籍資料建好了。")
except sqlite3.IntegrityError:
    print("書籍資料已存在。")

try:
    cur.execute("INSERT INTO member (id, name, borrow_limit) VALUES (1, '小明', 3)")
    print("會員資料建好了。")
except sqlite3.IntegrityError:
    print("會員資料已存在。")

cur.execute("SELECT * FROM book")
rows = cur.fetchall()
for id, name in rows:
    print(id, name)

conn.commit()
print("已存檔。")

conn.close()
print("已關閉。")


"""
import sqlite3
1. sqlite3.connect(檔案) : 開啟檔案，如果檔案不存在，則會自動建立一個新檔案。
2. 資料庫變數名稱.cursor() : 負責執行 SQL 指令的工具（拿一支下指令的筆）
   conn = sqlite3.connect("game.db")
   cur = conn.cursor()。
   cursor 前面接的就是要去處理的資料庫
3. cursor 變數名稱.execute("SQL 指令") : 寫入或查詢，輸入 SQL 指令，用雙引號是為了讓他變成字串給 SQL 看懂。
4. commit() : 確認存檔
   with open 會開啟跟關閉、自動存檔。
   sqlite3 不會自動存檔，一定要 commit。
5. 資料庫變數名稱.close() : 關閉檔案

SQL
- 建表 : CREATE TABLE book (id INTEGER, name TEXT)
    1. CREATE TABLE : 建立表格(SQL 的固定用語，習慣用大寫）
    2. book() : 表格名稱，() 放欄位，欄位用 , 隔開
    3. id INTEGER / name TEXT : 欄位名稱 + 資料型態
    4. 欄位 + 型態後面加上 PRIMARY KEY 代表 主 KEY。主 KEY 不能重複，重複時會出現 IntegrityError。

- 新增資料 : INSERT INTO book (id, name) VALUES (1, '魔戒')
    1. INSERT INTO book : 放進 book 表。
    2. (id, name) : 填那些欄位
    3. VALUES : 值如後面
    4. (1, '魔戒') : 依照順序對應。id 填 1、name 填魔戒

- 若沒表才建表 : CREATE TABLE IF NOT EXISTS book (id INTEGER, name TEXT)

- SELECT * FROM book
    1. SELECT : 讀取資料。
    2. * : 所有欄位，若填寫 name / id 等等，就是指選取該欄位。
    3. FROM book : 從某張表。
    4. SELECT 讀取、INSERT 修改，SELECT 只讀不改，不需要 commit。
    5. 用 變數 = .fetchall() 去接住查詢到的資料。

"""