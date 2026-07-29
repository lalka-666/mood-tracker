from contextlib import asynccontextmanager

import aiosqlite
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from db import (
    delete_entry_by_id,
    insertInTable,
    select_all_table,
    select_enries_for_day,
)
from schemas import EntryCreate, EntryResponse, ErrorResponse, to_entry_response


@asynccontextmanager 
async def lifespan(app: FastAPI):
    async with aiosqlite.connect("mood.db") as db:
        await db.execute("""
                        CREATE TABLE IF NOT EXISTS entries 
                            (
                                id INTEGER PRIMARY KEY, 
                                date TEXT NOT NULL DEFAULT CURRENT_DATE,
                                mood INTEGER,
                                note TEXT
                            )
                        """)
        await db.commit()
        print("чот создалось, проверяй")
        yield
        print("чот завершилось, проверяй")


app = FastAPI(lifespan=lifespan)
    
    
@app.exception_handller(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(message=str(exc)).model_dump()
    )

@app.get("/")
async def cho_zval():
    return {"че звал": "сларк?"}


@app.post("/entries", status_code=201)
async def create_entry(entry: EntryCreate):
    mood = entry.mood
    note = entry.note
    id = await insertInTable(mood, note)
    response = EntryResponse(id=id, mood=mood, note=note)
    return response
    

@app.get("/entries")
async def get_entries(date: str | None = None):
    if date:
        rows = await select_enries_for_day(date)
    else:
        rows = await select_all_table("entries")
    if not rows:
        raise HTTPException(status_code=404, detail="No entries found")
    response = await to_entry_response(rows)
    return response


@app.delete("/entries/{id}")
async def delete_entry(id: int):
    deleted = await delete_entry_by_id(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Entry not found")
    return {"Deleted\n"}