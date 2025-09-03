# @function_tool: get_order_status(order_id): Simulates fetching order status. Use is_enabled to toggle the tool (e.g., only enabled for "order" queries).
# Use error_function to return a friendly error if order_id not found.

from agents import function_tool
from data.simulated_API import fetch_order_data




@function_tool
def get_order_status(order_id, is_enable:bool = True):

    # Use is_enabled to toggle the tool (e.g., only enabled for "order" queries).
    if not is_enable:
        return {"error": f"Order status checking is currently disable"}
    
    # fake id and status
    fake_order_data = fetch_order_data(order_id)
    
    # Use error_function to return a friendly error if order_id not found.
    def error_function(order_id):
        return {"error": f"Order ID {order_id} not Found. Please check the number and try again."}

    # Fetch order status or return error
    return {"Order ID": order_id, 
            "Status": fake_order_data["status"],
            "Expencted Delivery": fake_order_data[""]} if order_id in fake_order_data else error_function(order_id)
   

    
