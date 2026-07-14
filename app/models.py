from pydantic import BaseModel


class Portfolio(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
