import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    price: int = Field(ge=0)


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