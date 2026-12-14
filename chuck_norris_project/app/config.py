import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = os.getenv(
        "APP_NAME",
        "Chuck Norris API"
    )

    BASE_URL = os.getenv(
        "CHUCK_API_URL",
        "https://api.chucknorris.io"
    )

    CACHE_TTL = int(
        os.getenv("CACHE_TTL","60")
    )

    CACHE_SIZE = int(
        os.getenv("CACHE_SIZE","100")
    )

settings = Settings()