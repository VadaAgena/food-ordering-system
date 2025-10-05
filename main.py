from pyscript import document

def process_order(event=None):
    food_items = [
        {"id": "chicken", "name": "Roasted Chicken", "price": 19.99},
        {"id": "spaghetti", "name": "Spaghetti w/ Meatballs", "price": 15.99},
        {"id": "adobo", "name": "Pork Adobo", "price": 24.99},
        {"id": "pandesal", "name": "Pandesal", "price": 10.99},
        {"id": "cake", "name": "Chocolate Cake", "price": 11.99},
        {"id": "banana", "name": "Banana Split", "price": 9.99},
        {"id": "water", "name": "Ice Water", "price": 0.99},
        {"id": "milkshake", "name": "Chocolate Milkshake", "price": 4.99},
        {"id": "lemonade", "name": "Lemonade", "price": 2.99}
    ]
    
    selected_items = []
    total = 0.0
    
    for item in food_items:
        checkbox = document.getElementById(item["id"])
        if checkbox.checked:
            selected_items.append(item["name"])
            total += item["price"]
    
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value
    
    if not selected_items:
        document.getElementById("orderSummary").innerHTML = "<p style='color: red;'>Please select at least one food item!</p>"
        return
    
    if not name or not address or not contact:
        document.getElementById("orderSummary").innerHTML = "<p style='color: red;'>Please fill in all customer information!</p>"
        return
    
    summary_html = f"""
    <div style="background: #f0f8ff; padding: 15px; border-radius: 5px;">
        <h2>Order Summary</h2>
        <p><strong>Customer Name:</strong> {name}</p>
        <p><strong>Delivery Address:</strong> {address}</p>
        <p><strong>Contact Number:</strong> {contact}</p>
        <hr>
        <p><strong>Ordered Items:</strong></p>
        <ul>
    """
    
    for item in selected_items:
        summary_html += f"<li>{item}</li>"
    
    summary_html += f"""
        </ul>
        <hr>
        <h3>Total Amount: P{total:.2f}</h3>
        <p>Thank you for your order! Your food will be delivered soon.</p>
    </div>
    """
    
    document.getElementById("orderSummary").innerHTML = summary_html