import os
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_NAME = "data/orders.db"
os.makedirs("data", exist_ok=True)

# डेटाबेस आणि टेबल तयार करणे
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT NOT NULL,
            items TEXT NOT NULL,
            total_price INTEGER NOT NULL,
            order_time TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# मेन्यू लिस्ट
MENU_ITEMS = [
    {"id": "vadapav", "name": "Vadapav (वडापाव)", "price": 15, "category": "Snacks"},
    {"id": "samosa", "name": "Samosa (समोसा)", "price": 18, "category": "Snacks"},
    {"id": "bhaji", "name": "Kanda Bhaji (भजी)", "price": 25, "category": "Snacks"},
    {"id": "bisleri", "name": "Bisleri Water (बिसलेरी)", "price": 20, "category": "Cold Drinks"},
    {"id": "slice", "name": "Slice Mango (स्लाईस)", "price": 20, "category": "Cold Drinks"},
    {"id": "mirinda", "name": "Mirinda (मिरिंडा)", "price": 20, "category": "Cold Drinks"}
]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        customer_name = request.form.get("customer_name")
        phone = request.form.get("phone")
        address = request.form.get("address")
        
        ordered_items = []
        total_price = 0
        
        for item in MENU_ITEMS:
            qty = int(request.form.get(f"qty_{item['id']}", 0))
            if qty > 0:
                item_total = qty * item["price"]
                total_price += item_total
                ordered_items.append(f"{item['name']} x {qty} (₹{item_total})")
        
        if ordered_items:
            items_str = ", ".join(ordered_items)
            order_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")
            
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO orders (customer_name, phone, address, items, total_price, order_time)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (customer_name, phone, address, items_str, total_price, order_time))
            conn.commit()
            conn.close()
            
            return render_template("index.html", menu=MENU_ITEMS, success=True, total=total_price)
            
    return render_template("index.html", menu=MENU_ITEMS, success=False)

@app.route("/admin")
def admin():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders ORDER BY id DESC")
    all_orders = cursor.fetchall()
    conn.close()
    return render_template("admin.html", orders=all_orders)

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
