from fastapi import FastAPI
from enum import StrEnum
from pydantic import BaseModel

class ModelName(StrEnum):
    alexnet = "AlexNet"
    resnet = "ResNet"
    lenet = "lenet"

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hi There, How are you !"}

# Path Parameters
@app.get("/items/{item_id}")
async def root(item_id: int):
    return {"item_id": item_id}

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if ModelName.lenet == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}

# File path in path parameter
@app.get("/files/{file_path:path}")
async def get_file_path(file_path:str):
    return {"file_path": file_path}

#Query Parameters
@app.get("/items")
async def get_items(skip: int = 0, limit: int = 10):
    db_items = [{"item_name": "Item1"}, {"item_name": "Item2"}, {"item_name": "Item3"}]
    return db_items[skip : skip + limit]

@app.get("/products/{product_id}")
async def get_products(product_id: int, q: str | None = None, short: bool = False):
    product = {"product_id": product_id}
    if q:
        product.update({"q": q})
    if not short:
        product.update({"description": "Hitted by False value"})

    return product

# Request Body
@app.post("/items")
async def post_items(item: Item):
    return (item)

@app.post("/items/tax/{item_id}")
async def post_items(item_id: int, item: Item):
    item_dict = item.model_dump()
    if item_dict["tax"] is not None:
        tax_with_price = item_dict["tax"] + item_dict["price"]
        item_dict.update({"tax_with_price": tax_with_price})
    result_item = {"item_id": item_id, **item_dict}
    return result_item