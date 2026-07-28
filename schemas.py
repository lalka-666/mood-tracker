from pydantic import BaseModel


class EntryResponse(BaseModel):
    id: int
    mood: int
    note: str | None = None
    date: str | None = None
    
    
class ErrorResponse(BaseModel):
    success: bool = False
    message: str
    error_code: str | None = None
    details: dict | None = None
    
        
async def to_entry_response(rows):
    response = []
    for row in rows:
        response.append(
            EntryResponse(
                id = row["id"],
                mood = row["mood"],
                note = row["note"],
                date = row["date"]
            )
        )
    return response
    