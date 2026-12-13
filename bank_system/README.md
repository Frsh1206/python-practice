# 銀行系統

用 Python 寫的銀行系統，練習 class 繼承、覆寫與依類型存讀檔。

## 功能

- 建立儲蓄帳戶或信用帳戶。
- 存款、取款、查看餘額。
- 離開時存檔，下次開啟時依帳戶類型讀回正確的物件。

## 類別設計

- Account：基本帳戶，存款（有餘額上限）、取款（餘額不足則失敗）。
- SavingsAccount(Account)：多一個利率 rate，add_interest() 計算利息。
- CreditAccount(Account)：多一個透支額度 limit，覆寫 withdraw，餘額最低可到 -limit。

## 使用技術

- Python 3
- json、os：存讀檔與檢查檔案是否存在。
- try / except ValueError：處理輸入錯誤。

## 如何執行

1. 安裝 Python 3
2. 下載 `bank_system.py`
3. 在終端機輸入：
    ```
    python bank_system.py
    ```
4. 選單選 4 離開存檔（account.json），直接關閉不會存檔。

## 學到的事

- 複習 class 的用法。
- 複習 json 的用法。
- 可以依類別去決定存讀檔的類型。
- return 只能用在 def 內。
- 成功失敗用布林值回傳，餘額剛好是 0 時，會被當成 False，成功會被判斷成失敗。