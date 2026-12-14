import httpx
import logging

from cachetools import TTLCache,cached
from threading import RLock

from app.config import settings

logger = logging.getLogger(__name__)

# Cache Configuration

joke_cache = TTLCache(
    maxsize=settings.CACHE_SIZE,
    ttl=settings.CACHE_TTL
)

# Threading safe configuration
cache_lock = RLock()

async def get_random_joke():

    with cache_lock:
        if "random_joke" in joke_cache:
            logger.info("Cache hit")
            return joke_cache["random_joke"]

    logger.info("Cache missed")

    url = f"{settings.BASE_URL}/jokes/random"

    # Extrenal API request

    async with httpx.AsyncClient(
        timeout=10
    ) as Client:
        response = await Client.get(url)
        response.raise_for_status()
        joke = response.json()

        joke_cache["random_joke"] = joke

        return joke