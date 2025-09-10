# api/main.py
from fastapi import FastAPI
from pydantic import BaseModel
from postal.parser import parse_address

app = FastAPI()

class AddressRequest(BaseModel):
    text: str

@app.post("/parse")
def parse(request: AddressRequest):
    parsed = parse_address(request.text)
    return {"parsed": parsed}