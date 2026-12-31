from pydantic import BaseModel, Field

from typing import Optional

from datetime import datetime
from decimal import Decimal
from uuid import UUID

class ItemList(BaseModel):
    item_name: str = Field(description="The name of the item being purchased")
    quantity: int = Field(description="number of items being bought",
                        gt=0)
    item_price: Decimal = Field(description="the price of an individual item", 
                        gt=0)

class ReceiptExtract(BaseModel):
    store_name: Optional[str] = Field(description="the name of the store where it was bought")
    purchase_date: Optional[datetime] = Field(description="the date when the items were bought")
    items: list[ItemList] = Field(description="a list of all the items being bought")

class ReceiptGeneralInfo(BaseModel):
    purchase_date: datetime
    store_name: str
    image_id: UUID