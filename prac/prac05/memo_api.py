from fastapi import FastAPI
from memo import memo_router
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI()

app.include_router(memo_router)

app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")