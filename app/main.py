from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Items API",
    description="Простий REST API з CRUD-операціями для сутності Item (ЛР1, CI/CD).",
    version="1.0.0",
)


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, examples=["Ноутбук"])
    description: Optional[str] = Field(None, max_length=500, examples=["Lenovo ThinkPad"])
    price: float = Field(..., ge=0, examples=[25000.0])
    quantity: int = Field(0, ge=0, examples=[3])


class Item(ItemCreate):
    id: int


# Сховище в пам'яті (БД для ЛР1 не обов'язкова)
_items: Dict[int, Item] = {}
_next_id = 1


def reset_storage() -> None:
    """Очищує сховище (використовується в тестах)."""
    global _next_id
    _items.clear()
    _next_id = 1


@app.get("/health", tags=["service"])
def health():
    return {"status": "ok"}


@app.get("/api/items", response_model=List[Item], tags=["items"])
def list_items():
    return list(_items.values())


@app.get("/api/items/{item_id}", response_model=Item, tags=["items"],
         responses={404: {"description": "Item not found"}})
def get_item(item_id: int):
    item = _items.get(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@app.post("/api/items", response_model=Item, status_code=status.HTTP_201_CREATED, tags=["items"])
def create_item(payload: ItemCreate):
    global _next_id
    item = Item(id=_next_id, **payload.model_dump())
    _items[item.id] = item
    _next_id += 1
    return item


@app.put("/api/items/{item_id}", response_model=Item, tags=["items"],
         responses={404: {"description": "Item not found"}})
def update_item(item_id: int, payload: ItemCreate):
    if item_id not in _items:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    item = Item(id=item_id, **payload.model_dump())
    _items[item_id] = item
    return item


@app.delete("/api/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["items"],
            responses={404: {"description": "Item not found"}})
def delete_item(item_id: int):
    if _items.pop(item_id, None) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
