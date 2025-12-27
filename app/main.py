from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from services.url_service import create_short_url, resolve_short_url
from config import DEFAULT_EXPIRY_DAYS
from models import ShortenRequest

app = FastAPI(
    title="URL Shortener API",
    version="1.0.0",
)

@app.post("/shorten")
def shorten(payload: ShortenRequest):
    short_code = create_short_url(
        payload.original_url,
        DEFAULT_EXPIRY_DAYS
    )
    return {"short_code": short_code}

@app.get("/{short_code}")
def redirect(short_code: str):
    item = resolve_short_url(short_code)
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return RedirectResponse(item["original_url"])
