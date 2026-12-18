from fastapi import FastAPI
from enum import StrEnum

class ModelName(StrEnum):
    alexnet = "AlexNet"
    resnet = "ResNet"
    lenet = "lenet"

app = FastAPI()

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

@app.get("/files/{file_path:path}")
async def get_file_path(file_path:str):
    