from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


app = FastAPI()


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=20)
    price: int = Field(ge=0)


class PriceUpdate(BaseModel):
    price: int = Field(ge=0)


items = [
    {"id": 1, "name": "鐵劍", "price": 350},
    {"id": 2, "name": "木弓", "price": 350},
    {"id": 3, "name": "盔甲", "price": 400}
]


@app.get("/items")
def list_items():
    return items


@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="找不到道具。")


@app.post("/items", status_code=201)
def add_item(item: ItemCreate):
    name = item.name.strip()
    if name == "":
        raise HTTPException(status_code=422, detail="道具名稱不得為空。")
    new_id = items[-1]["id"] + 1
    new_item = {"id": new_id, "name": name, "price": item.price}
    items.append(new_item)
    return new_item


@app.patch("/items/{item_id}")
def update_price(item_id: int, data: PriceUpdate):
    for item in items:
        if item["id"] == item_id:
            item["price"] = data.price
            return item
    raise HTTPException(status_code=404, detail="找不到道具。")


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            items.remove(item)
            return
    raise HTTPException(status_code=404, detail="找不到道具。")