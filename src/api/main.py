from fastapi import FastAPI
from pydantic import BaseModel
from src.pipeline import run_pipeline

app = FastAPI()


class QueryRequest(BaseModel):
    query: str


@app.post("/research")
def research(query_request: QueryRequest):
    results = run_pipeline(query_request.query)
    return {"results": results}
