from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route("/pedido")
def pedido():
    cantidad = float(request.args["cantidad"])
    precio = float(request.args["precio"])

    datos = {"cantidad": cantidad, "precio": precio}

    respuesta = requests.post("http://procesador:5001/calcular", json=datos)

    return jsonify(respuesta.json())

app.run(host="0.0.0.0", port=5000)