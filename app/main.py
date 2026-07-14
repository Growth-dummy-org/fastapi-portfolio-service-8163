from fastapi import FastAPI

from . import store
from .models import Portfolio

# build variant 1
app = FastAPI(title="Portfolio service", version="0.1.1")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/portfolios")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/portfolios")
def create(item: Portfolio):
    store.add(item.name)
    return item
