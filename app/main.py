from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
	name: str
	price: float
	is_active: bool

	
@app.get("/")
def hello():
	return {"message": "Billing APi is running wit new messsage."}

@app.get("/items/{item_id}")

def item_detail(item_id: int,  q: str | None = None):
   return {"item_id": item_id, "q": q}

@app.put("items/{item_id}")

def update_item(item_id: int, item: Item):
	return {"item_name": item.name, "item_price": item.price, "active": item.is_active, "item_id": item_id}


