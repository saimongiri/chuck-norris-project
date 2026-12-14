
from fastapi import FastAPI, HTTPException
import httpx
import logging

from app.chuck_api import get_random_joke
from app.models import APIResponse
from app.config import settings

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title=settings.APP_NAME,
    description="Chuck Norris Joke API",
    version="1.0.0"
)


@app.get("/", tags=["Home"])
async def home():
    return {
        "message": "Chuck Norris API is running"
    }


@app.get(
    "/jokes/random",
    response_model=APIResponse,
    tags=["Jokes"]
)
async def random_joke():

    try:
        joke = await get_random_joke()

        return {
            "success": True,
            "data": joke
        }

    except httpx.HTTPError:
        raise HTTPException(
            status_code=502,
            detail="External API unavailable"
        )
