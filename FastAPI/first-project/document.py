from fastapi import FastAPI, HTTPException, status, Depends, BackgroundTasks
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
import time, httpx

app = FastAPI()

security = HTTPBearer()

class ExtractRequest(BaseModel):
    file_id: str = Field(min_length = 1)
    callback_url: str

def require_bearer(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    if not token.startswith("Bearer "):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Missing Token")

def long_task(request: ExtractRequest):
    time.sleep(5)
    httpx.put(request.callback_url, json = {"FileUID": request.file_id, "Status": "Processed"})

@app.post("/api/document", dependencies = [Depends(require_bearer)])
async def document_extraction(request: ExtractRequest, bg: BackgroundTasks):
    bg.add_task(long_task, request)
    return {"IsSuccess": True}