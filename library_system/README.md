# 圖書館系統

用 Python 寫的命令列圖書館系統，練習 class、繼承與 JSON 存讀檔。

## 功能

- 借書、還書、查看已借閱書籍。
- 會員分為一般會員與 VIP 會員，VIP 會員有借書數量上限。
- 離開時自動存檔，下次開啟時讀回會員與書籍庫存。

## 類別設計

- Book：書的編號、名稱、庫存
- Member：一般會員，借書、還書，記錄已借書籍。
- VIPMember(Member)：繼承 Member，覆寫 borrow_book，多一個借書上限 limit。

## 使用技術

- Python 3
- json、os：存讀檔與檢查檔案是否存在。
- try / except ValueError：處理輸入錯誤。

## 如何執行

1. 安裝 Python 3
2. 下載 `library_system.py`
3. 在終端機輸入：
    ```
    python library_system.py
    ```
4. 選單選 4 離開存檔（member.json、book.json），直接關閉不會存檔。

## 學到的事

- class 的用法。
- json 的用法。
- 繼承與覆寫、super() 的用法。
- JSON 的 key 讀回來一律是字串。