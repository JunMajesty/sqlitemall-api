"""Schemas forked from https://github.com/gordthompson/fastapi-tutorial-mssql."""
from datetime import datetime
from pydantic import BaseModel, Field

class ItemSchema(BaseModel):
    title: str = Field(..., max_length=255)
    description: str = Field(..., max_length=255)

class ItemDB(ItemSchema):
    id: int
    created_date: datetime | None = None
