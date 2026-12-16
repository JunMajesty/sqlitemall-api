"""CRUD layer. Added server-side pagination and count()."""
from sqlalchemy import func, select
from app.api.models import ItemSchema
from app.db import database, items

async def post(payload: ItemSchema):
    return await database.execute(items.insert().values(title=payload.title, description=payload.description))

async def get(id: int):
    return await database.fetch_one(items.select().where(id == items.c.id))

async def get_all(limit: int = 100, offset: int = 0):
    q = items.select().order_by(items.c.created_date.desc(), items.c.id.desc()).limit(limit).offset(offset)
    return await database.fetch_all(q)

async def count():
    return await database.fetch_one(select(func.count()).select_from(items))

async def put(id: int, payload: ItemSchema):
    q = items.update().where(id == items.c.id).values(title=payload.title, description=payload.description).returning(items.c.id)
    return await database.execute(q)

async def delete(id: int):
    return await database.execute(items.delete().where(id == items.c.id))
