from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory store for products
products = []

@app.route("/products", methods=["GET", "POST"])
def handle_products():
    if request.method == "POST":
        product = request.json
        products.append(product)
        return jsonify(product), 201

    # GET request
    category = request.args.get("category")
    if category:
        filtered = [p for p in products if p.get("category") == category]
        return jsonify(filtered), 200

    return jsonify(products), 200

@app.route("/products/<int:product_id>", methods=["GET", "PUT", "DELETE"])
def handle_single_product(product_id):
    # Find product by index (since no DB)
    if product_id < 1 or product_id > len(products):
        return jsonify({"error": "Product not found"}), 404

    if request.method == "GET":
        return jsonify(products[product_id - 1]), 200

    if request.method == "PUT":
        data = request.json
        products[product_id - 1].update(data)
        return jsonify(products[product_id - 1]), 200

    if request.method == "DELETE":
        deleted = products.pop(product_id - 1)
        return jsonify({"deleted": deleted}), 200
