import random
from app.logger import logger

def place_order(data):
    try:
        logger.info(f"Placing order: {data}")

        mock_response = {
            "orderId": random.randint(100000, 999999),
            "status": "FILLED" if data.order_type == "MARKET" else "NEW",
            "executedQty": str(data.quantity),
            "avgPrice": "78000"
        }

        logger.info(f"Mock response: {mock_response}")

        return mock_response

    except Exception as e:
        logger.error(f"Order error: {str(e)}")
        raise Exception(f"Order failed: {str(e)}")