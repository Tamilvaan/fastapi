from pydantic import BaseModel

class RepoBase(BaseModel):
    owner: str
    name: str

class RepoCreate(RepoBase):
    pass

class RepoUpdate(BaseModel):
    stars: int | None = None
    url: str | None = None

class RepoResponse(RepoBase):
    id: int
    stars: int | None
    url: str | None

    class Config:
        orm_mode = True
