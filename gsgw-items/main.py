from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float
    notes: str | None = None

items = [
    {
        "name": "Bloodsucking Cutlery",
        "price": 14999999,
        "notes": None
    },
    {
        "name": "Wide-Range Walkie-Talkie",
        "price": 4999999,
        "notes": None
    },
    {
        "name": "Alice Picnic Set",
        "price": 11999999,
        "notes": None
    },
    {
        "name": "We Can Help!",
        "price": 66666666,
        "notes": None
    },
    {
        "name": "Silver Serpent",
        "price": 19999999,
        "notes": "Previously on sale for ₩4,999,999"
    },
    {
        "name": "Happy Maker",
        "price": 27999999,
        "notes": None
    },
    {
        "name": "Nostalgia Candy",
        "price": 12999999,
        "notes": None
    },
    {
        "name": "Wrapper 12B357",
        "price": 14999999,
        "notes": None
    },
    {
        "name": "Necronomicon",
        "price": 49999999,
        "notes": None
    },
    {
        "name": "Bloodbathtub",
        "price": 29999999,
        "notes": None
    },
    {
        "name": "Mysterious Candle Kit",
        "price": 19999999,
        "notes": None
    },
    {
        "name": "Snow White's Apple",
        "price": 11999999,
        "notes": None
    }
]

@app.get("/")
def read_root():
    return {"message": "This is not an official api. This a fanmade api for all the items from the alien store in the novel 'Got Dropped into a Ghost Story, Still Gotta Work' by Baek Deok-su",
            "endpoints": {
                "/items": "Get all items",
                "/items/{item_name}": "Get a specific item",
                "/items POST": "Add an item"
            }}

@app.get("/items")
def get_all_items():
    return items

@app.get("/items/{item_name}")
def get_item(item_name: str):
    for item in items:
        if item["name"].lower() == item_name.lower():
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.post("/items")
def create_item(item: Item):
    items.append(item.model_dump())
    return {"status": "Item added", "item": item}