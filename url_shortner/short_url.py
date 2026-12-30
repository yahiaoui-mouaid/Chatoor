import secrets
import string
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

app = FastAPI()

# In-memory storage: {short_code: original_url}, 
# no Data Base needed for this challenge
url_store: dict[str, str] = {}

ALPHABET = string.ascii_letters + string.digits


class URLRequest(BaseModel):
    url: HttpUrl


def generate_short_code(length: int = 6) -> str:
    while True:
        code = "".join(secrets.choice(ALPHABET) for _ in range(length))
        if code not in url_store:
            return code


@app.post("/shorten")
def shorten_url(payload: URLRequest, request: Request):
    short_code = generate_short_code()
    original_url = str(payload.url)
    url_store[short_code] = original_url

    short_url = f"{request.base_url}{short_code}"
    return {"short_code": short_code, "short_url": short_url}


@app.get("/{short_code}")
def redirect_to_url(short_code: str):
    original_url = url_store.get(short_code)
    if not original_url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return RedirectResponse(url=original_url, status_code=307)
