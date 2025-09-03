
# Fetch order status using a simulated API (function tool)

from agents import function_tool


@function_tool
def fetch_order_data(order_id:str):

    fake_data = {

        "10001": {"status": "Shipped", "expected_delivery": "05-09-2025"},
        "10002": {"status": "Processing", "expected_delivery": "08-09-2025"},

    }
    
    # dict.get(key, default) tries to retrieve the value for the given key from the dictionary.
                        # key,          default value
    return fake_data.get(order_id, {"error": "Order ID not found"})