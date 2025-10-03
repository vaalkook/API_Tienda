from flask import Flask, request, jsonify

app = Flask(__name__)

productos = [
    {"id": 1, "nombre": "Laptop", "precio": 15000},
    {"id": 2, "nombre": "Mouse", "precio": 250},
]

@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"mensaje": "API funcionando correctamente"}), 200

@app.route("/productos", methods=["GET"])
def get_productos():
    return jsonify({"productos": productos}), 200

@app.route("/productos", methods=["POST"])
def add_producto():
    data = request.get_json()
    if not data or "nombre" not in data or "precio" not in data:
        return jsonify({"error": "Datos incompletos"}), 400
    
    nuevo = {
        "id": len(productos) + 1,
        "nombre": data["nombre"],
        "precio": data["precio"]
    }
    productos.append(nuevo)
    return jsonify({"mensaje": "Producto agregado", "producto": nuevo}), 201


if __name__ == "__main__":
    app.run(debug=True)
