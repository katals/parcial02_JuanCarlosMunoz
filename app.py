from flask import Flask, jsonify, request
import math

app = Flask(__name__)

def calcular_factorial(n):
    if n < 0:
        return None
    return math.factorial(n)

def es_par(n):
    return "par" if n % 2 == 0 else "impar"

@app.route('/factorial/<int:n>', methods=['GET'])
def obtener_factorial(n):
    factorial = calcular_factorial(n)
    if factorial is None:
        return jsonify({
            "error": "El número debe ser no negativo."
        }), 400

    etiqueta = es_par(factorial)

    respuesta = {
        "numero_recibido": n,
        "factorial": factorial,
        "etiqueta": etiqueta
    }

    return jsonify(respuesta), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)