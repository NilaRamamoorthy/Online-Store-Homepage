from flask import Flask, render_template

app = Flask(__name__)

@app.route("/products")
def products():
    product_list = [
        {"name": "Smartphone", "price": "$499", "in_stock": True, "image": "phone.jpg"},
        {"name": "Laptop", "price": "$899", "in_stock": False, "image": "laptop.webp"},
        {"name": "Smartwatch", "price": "$199", "in_stock": True, "image": "watch.webp"}
    ]
    return render_template("products.html", products=product_list)

if __name__ == "__main__":
    app.run(debug=False)
