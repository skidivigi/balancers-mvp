import os
from fastapi import FastAPI

app = FastAPI()

INSTANCE_NAME = os.getenv("INSTANCE_NAME", "unknown")


@app.get("/")
def root():
    return {
        "instance": INSTANCE_NAME
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "instance": INSTANCE_NAME
    }