from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str | Optional[str] = None
    price: float
    tax: float | Optional[float] = None


app = FastAPI()

fake_items_db = [
    {"item_name": "Foo"},
    {"item_name": "Bar"},
    {"item_name": "Baz"}
]

@app.post("/items")
async def create_item(item: Item):
    print("item type:", type(item))
    print("item:", item)
    return item


@app.get("/", 
         summary="간단한 API", 
        #  description="매우 간단", 
         tags=["Simple"])
def root():
    """
    이것은 매우 간단한 API 입니다. 
    """
    return {"message": "Hello world - wsk"}

@app.get("/items/all")
async def read_all_items():
    return {"item_id": "all items"}

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}

