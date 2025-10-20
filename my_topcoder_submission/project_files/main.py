from fastapi import FastAPI
from models import SanitizedUser

app = FastAPI()


@app.post("/sanitize")
async def sanitize_data():
    pass
