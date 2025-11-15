from flask import Flask, render_template, request, jsonify
from chatbot import buscar_producto_en_texto, construir_contexto, preguntar_a_modelo

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")

    encontrados = buscar_producto_en_texto(user_message)
    contexto = construir_contexto(encontrados)
    respuesta = preguntar_a_modelo(user_message, contexto)

    return jsonify({"reply": respuesta})

if __name__ == "__main__":
    app.run(debug=True)
