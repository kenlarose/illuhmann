from pydantic import BaseModel, Field


class Chunk(BaseModel):
    chunk_id: str
    source: str
    page: int = Field(gt=0)
    text: str = Field(min_length=1)
    token_count: int = Field(gt=0)


class Page(BaseModel):
    page: int = Field(gt=0)
    text: str = Field(min_length=1)
