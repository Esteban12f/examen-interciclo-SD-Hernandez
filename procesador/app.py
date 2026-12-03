from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/calcular", methods=["POST"])
def calcular():
    datos = request.get_json()
    cantidad = float(datos["cantidad"])
    precio = float(datos["precio"])
    subtotal = cantidad * precio

    return jsonify({"subtotal": subtotal})

app.run(host="0.0.0.0", port=5001)
