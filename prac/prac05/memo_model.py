from pydantic import BaseModel,Field

class Memo(BaseModel):
    title: str
    content: str
    num: int | None = Field(default=None, ge=1)
    pinned: bool = False