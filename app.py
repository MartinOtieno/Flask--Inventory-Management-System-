from flask import Flask, jsonify, request
from services import fetch_product   # 👈 import your API function

app = Flask(__name__)

# Mock database
inventory = []
current_id = 1


# =========================
# GET ALL ITEMS
# =========================
@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory)


# =========================
# GET SINGLE ITEM
# =========================
@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item)

    return jsonify({"error": "Item not found"}), 404


# =========================
# ADD ITEM
# =========================
@app.route('/inventory', methods=['POST'])
def add_item():
    global current_id

    data = request.json
    barcode = data.get("barcode")

    product_data = fetch_product(barcode)

    if not product_data:
        return jsonify({"error": "Product not found in API"}), 400

    new_item = {
        "id": current_id,
        "product_name": product_data["product_name"],
        "brand": product_data["brand"],
        "ingredients": product_data["ingredients"],
        "price": data.get("price"),
        "stock": data.get("stock"),
        "barcode": barcode
    }

    inventory.append(new_item)
    current_id += 1

    return jsonify(new_item), 201


# =========================
# UPDATE ITEM
# =========================
@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    data = request.json

    for item in inventory:
        if item["id"] == item_id:
            item["price"] = data.get("price", item["price"])
            item["stock"] = data.get("stock", item["stock"])

            return jsonify(item)

    return jsonify({"error": "Item not found"}), 404


# =========================
# DELETE ITEM
# =========================
@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global inventory

    inventory = [item for item in inventory if item["id"] != item_id]

    return jsonify({"message": "Item deleted"})


# =========================
# RUN SERVER
# =========================
if __name__ == '__main__':
    app.run(debug=True)