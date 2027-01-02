# 1. Mock database (pretend this is a real backend API)
ORDERS = {
    "ORD-104": {"status": "Shipped", "eta": "Tomorrow by 6 PM"},
    "ORD-209": {"status": "Processing", "eta": "In 2 days"},
}

# 2. Tool (a normal Python function to fetch real data)
def get_order(order_id: str) -> dict:
    order = ORDERS.get(order_id.upper())
    if not order:
        return {"error": f"Order {order_id} was not found."}
    return order

# 3. Guard + Tool Router + Context Pack
def handle_message(user_message: str) -> str:
    msg = user_message.strip()
    if not msg:
        return "Guard: Please type a question so I can help."

    if "ORD-" not in msg.upper():
        return "Guard: Please share your order ID (e.g., ORD-104) so I can check."

    # Grab the order ID token
    order_id = next(word for word in msg.upper().split() if word.startswith("ORD-")).strip("?.!")
    result = get_order(order_id)

    if "error" in result:
        return f"Tool Result: {result['error']} Want me to escalate to a human?"

    return f"Context -> Status: {result['status']}, ETA: {result['eta']}"

# 4. Run the 3 test cases
for test in ["", "Where is my order?", "Where is ORD-104?", "Check ORD-999 please"]:
    print(f"User: {test!r}\nAgent: {handle_message(test)}\n")