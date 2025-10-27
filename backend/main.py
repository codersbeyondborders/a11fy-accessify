from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="a11fy-Accessify Multi-Agent System",
    version="0.1.0",
)

class UrlInput(BaseModel):
    url: str

@app.get("/")
def read_root():
    return {"message": "a11fy-Accessify Orchestrator is running."}

@app.post("/agent/run")
async def agent_run(payload: UrlInput):
    # This will be the entry point for our Orchestrator Agent
    return {"status": "Orchestrator not yet implemented.", "url": payload.url}