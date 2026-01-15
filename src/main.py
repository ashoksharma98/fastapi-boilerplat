from dotenv import load_dotenv

from fastapi import FastAPI
from pydantic import BaseModel

from src.core.config import settings

load_dotenv()


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
)


class HealthCheckResponse(BaseModel):
    status: bool
    message: str


@app.get("/health", response_model=HealthCheckResponse)
def health_check():
    return {"status": True, "message": "ok"}
