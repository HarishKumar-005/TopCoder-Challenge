from fastapi import FastAPI, HTTPException
from models import SanitizedUser, RawTextInput

app = FastAPI()


@app.post("/sanitize")
async def sanitize_data(payload: RawTextInput):
    """
    Competitors must replace this logic with their AI-generated solution.
    """
    # This ensures the stub fails with a clear "Not Implemented" error
    # for the competitor, rather than a confusing 422 error.
    raise HTTPException(status_code=501, detail="Not Implemented")
