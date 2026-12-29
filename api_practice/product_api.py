# 從 fastapi、pydantic 套件拿出需要的工具。
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


# 建立 API 主程式，負責登記網址、分配請求。
app = FastAPI()


class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=30)
    stock: int = Field(ge=0)


class StockUpdate(BaseModel):
    stock: int = Field(ge=0)
    

products = [
    {"id": 1, "name": "綠茶", "stock": 5},
    {"id": 2, "name": "咖啡", "stock": 5}
]


# 查看商品清單。
@app.get("/products")
def list_products():
    return products


# 查看商品。
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="找不到此商品。")


# 新增商品。
@app.post("/products", status_code=201)
def add_product(product: ProductCreate):
    new_name = product.name.strip()
    if new_name == "":
        raise HTTPException(status_code=422, detail="商品名稱不得為空。")
    new_id = products[-1]["id"] + 1
    new_product = {"id": new_id, "name": new_name, "stock": product.stock}
    products.append(new_product)
    return new_product


# 修改商品庫存。
@app.patch("/products/{product_id}")
def update_stock(product_id: int, data: StockUpdate):
    for product in products:
        if product["id"] == product_id:
            product["stock"] = data.stock
            return product
    raise HTTPException(status_code=404, detail="找不到此商品。")


# 刪除商品（此處刪除可應用於購物車等用途，若為會員資料、訂單等則需要軟刪除）。
@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return
    raise HTTPException(status_code=404, detail="找不到此商品。")