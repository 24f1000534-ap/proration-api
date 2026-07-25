from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: float
    days_in_actual_month: float
    spec: str

@app.post("/prorate")
def prorate(req: ProrationRequest):
    price_diff = req.new_price - req.old_price

    if req.spec == "v1":
        charge = price_diff * (req.days_remaining / 30)
    else:  # "v2"
        charge = price_diff * (req.days_remaining / req.days_in_actual_month)

    return {"charge": charge}