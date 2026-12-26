
# Sample order database
orders = {
    "A123": {
        "order_id": "A123",
        "status": "Shipped",
        "product": "Laptop",
        "estimated_delivery": "28 December 2026"
    },
    "B456": {
        "order_id": "B456",
        "status": "Processing",
        "product": "Headphones",
        "estimated_delivery": "30 December 2026"
    },
    "C789": {
        "order_id": "C789",
        "status": "Delivered",
        "product": "Smartphone",
        "estimated_delivery": "24 December 2026"
    },
    "D234": {
        "order_id": "D234",
        "status": "Out for delivery",
        "product": "Smartwatch",
        "estimated_delivery": "26 December 2026"
    },
    "E567": {
        "order_id": "E567",
        "status": "Cancelled",
        "product": "Keyboard",
        "estimated_delivery": "Not applicable"
    },
    "F890": {
        "order_id": "F890",
        "status": "Processing",
        "product": "Mouse",
        "estimated_delivery": "31 December 2026"
    }
}


# Function to check order status
def lookup_order_status(order_id: str) -> dict:
    order = orders.get(order_id.upper())

    if order:
        return order

    return {
        "error": f"Order ID {order_id} was not found."
    }


# Test the function
if __name__ == "__main__":
    print(lookup_order_status("A123"))
    print(lookup_order_status("Z999"))
