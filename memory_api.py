from fastapi import FastAPI
from pydantic import BaseModel
from memory import store_object, recall_object

app = FastAPI()

class StoreRequest(BaseModel):
    object_name: str
    location: str
    nearby_objects: list[str] = []

class RecallRequest(BaseModel):
    object_name: str

@app.post("/memory/store")
def store(req: StoreRequest):
    return store_object(req.object_name, req.location, req.nearby_objects)

@app.post("/memory/recall")
def recall(req: RecallRequest):
    return recall_object(req.object_name)