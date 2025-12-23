from fastapi import FastAPI
import requests
import uuid

app = FastAPI()

PAYMENT_SERVICE_URL = "http://payment-service:8001/payments"

@app.post("/orders")
def create_order():
    order_id = str(uuid.uuid4())
    amount = 100.0

    print(f"[ORDER] Creating order {order_id}")

    response = requests.post(
        PAYMENT_SERVICE_URL,
        json={
            "order_id": order_id,
            "amount": amount
        },
        timeout=5
    )

    print(f"[ORDER] Payment response: {response.json()}")

    return {
        "order_id": order_id,
        "payment_status": response.json()["status"]
    }

