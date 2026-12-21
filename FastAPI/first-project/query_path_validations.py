from fastapi import FastAPI, Query, Path
from typing import Annotated
from pydantic import AfterValidator, BaseModel, Field
import random
from datetime import date

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str | None
    price: float
    tax: float | None

@app.get("/")
async def root():
    return ({"message":"Hello!"})

@app.get("/items/{item_id}")
async def read_items(item_id: int, 
        q: Annotated[str | None, 
            Query(
                min_length = 3,
                title = "Title Check",
                description = "Description Check",                
                max_length = 10
            )] = None
    ):
    result_dict = {"item_id": item_id}
    if q is not None:
        result_dict.update({"q": q})
    return result_dict

def check_valid_id(id: str):
    if not id.startswith(("Py-1", "Py-2", "Py-3")):
        raise ValueError("Id must start with Py")
    return id

data = {
    "Py-1": "Python One",
    "Py-2": "Python Two",
    "Py-3": "Python Three"
}

@app.get("/custom_validations/{item_id}")
async def custome_validations(item_id: Annotated[int, Path(title = "Item ID", ge = 1)], 
        q: Annotated[str | None, AfterValidator(check_valid_id)] = None
    ):
    result_dict = {"item_id": item_id}
    if q:
        item = data.get(q)
    else:
        q, item = random.choice(list(data.items()))
    return {"q": q, "item": item}

class Filter(BaseModel):
    limit: int = Field(10, ge = 0, le = 20)
    offset: int = Field(0)

class DateRange(BaseModel):
    start: date
    end: date

@app.get("/query_model")
async def query_parameter_model(
    filter: Annotated[Filter, Query()],
    date_range: Annotated[DateRange, Query()] = None
):
    return {"filter": filter, "date_range": date_range}


@app.post("/items")
async def return_type(item: Item) -> Item:
    return item

@app.post("/items1", response_model = Item)
async def response_type(item: Item) -> Any:
    return item