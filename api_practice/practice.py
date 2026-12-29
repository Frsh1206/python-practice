# 從 fastapi(套件) 拿出 FastAPI(Class) 來用。 
from fastapi import FastAPI

app = FastAPI()

items = [
        {"id": 1, "name": "生命藥水", "price": 500},
        {"id": 2, "name": "魔力藥水", "price": 500},
        {"id": 3, "name": "綜合藥水", "price": 1000},
]

# 裝飾器，有人用 GET 來到 / 這個網址時，執行下面的函式。
@app.get("/")
def home():
    return {"message": "歡迎來到道具商店"}

@app.get("/items")
def list_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
