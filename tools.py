from database import order_collection , tickets_collection 
from datetime import timezone , datetime


def get_order_status(order_id: str):

    """Look up a cusstomer order using order_id """
    order_dict = [{
            "order_id": "101",
            "customer_name": "maya",
            "item":"mechanical keyboard",
            "status": "shipped"},
        {
            "order_id": "102",
            "customer_name": "naya",
            "item":"USB-C",
            "status": "Delivered"
        }]

    if order_collection.count_documents({}) == 0:
        order_collection.insert_many(order_dict.copy())

    orders_fatch = order_collection.find_one({"order_id":order_id},{"_id":0})
    if not orders_fatch:
        return {
            "message":"The Order not Found "
            }
    return {
        "message" : "Order is Founded",
        "detail" : orders_fatch
    } 

def create_ticket(order_id:str , issue:str):

    """Opens a support ticket when a customer reports a problem with an order"""
    ticket_dict = {
            "order_id" : order_id,
            "issue" : issue,
            "status" : "open",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    tickets_collection.insert_one(ticket_dict.copy())

    return {
        "status" : " Open ",
        "detail": ticket_dict
    }
