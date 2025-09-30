from fastapi import APIRouter

router = APIRouter()

# In-memory storage for demo
items = []

@router.get("/items")
async def get_items():
    return {"items": items}

@router.post("/items")
async def create_item(item: dict):
    items.append(item)
    return {"message": "Item created", "item": item}