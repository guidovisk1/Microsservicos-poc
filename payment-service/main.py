from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI()

class PaymentRequest(BaseModel):
    order_id: str
    amount: float

@app.post("/payments")
def process_payment(payment: PaymentRequest):
    print(f"[PAYMENT] Processing payment for order {payment.order_id}")
    time.sleep(1)  # simula processamento
    print(f"[PAYMENT] Payment approved for order {payment.order_id}")

    return {
        "status": "APPROVED",
        "order_id": payment.order_id
    }

