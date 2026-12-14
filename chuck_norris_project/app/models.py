from pydantic import BaseModel,HttpUrl

class JokeResponse(BaseModel):
    categories : list[str]
    created_at : str
    icon_url : HttpUrl
    id : str
    updated_at : str
    url : HttpUrl
    value : str

class APIResponse(BaseModel):
    success : bool
    data : JokeResponse