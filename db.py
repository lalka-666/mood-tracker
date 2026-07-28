import aiosqlite


async def insertInTable(mood, note):
    async with aiosqlite.connect("mood.db") as db:
        cursor = await db.execute(
        "INSERT INTO entries (mood, note) VALUES(?, ?)",
        (mood, note)
    )
        await db.commit()
        return cursor.lastrowid
    
    
async def select_all_table(table_name: str):
    async with aiosqlite.connect("mood.db") as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(f"SELECT * FROM {table_name}")
        rows = await cursor.fetchall()
        return rows
    

async def select_enries_for_day(date: str):    
    async with aiosqlite.connect("mood.db") as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM entries WHERE date=?", (date,))
        rows = await cursor.fetchall()
        return rows


async def delete_entry_by_id(id: int):
    async with aiosqlite.connect("mood.db") as db:
        cursor = await db.execute("DELETE FROM entries WHERE id=?", (id,))
        await db.commit()
        return cursor.rowcount != 0
