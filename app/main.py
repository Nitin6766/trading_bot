from fastapi import FastAPI, HTTPException
from app.schemas import OrderRequest
from app.orders import place_order

app = FastAPI(title="Trading Bot API")

@app.get("/")
def root():
    return {"message": "Trading Bot Running 🚀"}

@app.post("/order")
def create_order(order: OrderRequest):
    try:
        result = place_order(order)
        return {
            "message": "Order placed successfully",
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))