from pydantic import BaseModel
from typing import Optional

class JobResponse(BaseModel):
    id: int
    code: str
    title: str
    location: str
    country_name: Optional[str]  # <-- Only the name, not nested

    class Config:
        orm_mode = True
