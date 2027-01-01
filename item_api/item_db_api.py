import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


# 新增道具用的 class
class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    price: int = Field(ge=0)


# 修改道具資料用的 class
class PriceUpdate(BaseModel):
    price: int = Field(ge=0)


# 查詢道具清單
@app.get("/items")
def list_items():
    items = []
    conn = sqlite3.connect("items.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name, price FROM items")
    rows = cur.fetchall()
    for row in rows:
        item_id = row[0]
        name = row[1]
        price = row[2]
        item = {"id": item_id, "name": name, "price": price}
        items.append(item)
    conn.close()
    return items


# 新增道具
@app.post("/items", status_code=201)
def add_item(item: ItemCreate):
    new_name = item.name.strip()
    new_price = item.price
    if new_name == "":
        raise HTTPException(status_code=422, detail="道具名稱不得為空。")
    conn = sqlite3.connect("items.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO items (name, price) VALUES (?, ?)", (new_name, new_price))
    conn.commit()
    new_id = cur.lastrowid
    conn.close()
    new_item = {"id": new_id, "name": new_name, "price": new_price}
    return new_item


# 查詢道具
@app.get("/items/{item_id}")
def get_item(item_id: int):
    conn = sqlite3.connect("items.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name, price FROM items WHERE id = ?", (item_id,))
    row = cur.fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="找不到道具。")
    item = {"id": row[0],"name": row[1], "price": row[2]}
    return item


# 修改道具資料
@app.patch("/items/{item_id}")
def update_item(item_id: int, date: PriceUpdate):
    new_price = date.price
    conn = sqlite3.connect("items.db")
    cur = conn.cursor()
    cur.execute("UPDATE items SET price = ? WHERE id = ?", (new_price, item_id))
    conn.commit()
    changed = cur.rowcount # 查詢上一個陳述句影響幾筆資料。UPDATE 不會報錯，需要用這個確認。
    cur.execute("SELECT id, name, price FROM items WHERE id = ?", (item_id,))
    row = cur.fetchone()
    conn.close() # raise 不能放在 close 前面，如果先走到 raise 就會停止函式，資料庫不會正常關閉連線。
    if changed == 0:
        raise HTTPException(status_code=404, detail="找不到道具。")
    new_item = {"id": row[0], "name": row[1], "price": row[2]}
    return new_item


# 刪除道具資料（非軟刪除）
@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    conn = sqlite3.connect("items.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM items WHERE id = ?", (item_id,))
    changed = cur.rowcount
    conn.commit()
    conn.close()
    if changed == 0:
        raise HTTPException(status_code=404, detail="找不到道具。")

