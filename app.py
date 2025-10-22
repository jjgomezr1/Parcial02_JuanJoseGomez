from flask import Flask, jsonify
import math

app = Flask(__name__)

@app.route('/<int:num>', methods=['GET'])
def factorial_service(num):
    etiqueta = "impar" if num % 2 != 0 else "par"
    response = {
        "numero_recibido": num,
        "factorial_numero": math.factorial(num),
        "etiqueta": etiqueta
    }
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)