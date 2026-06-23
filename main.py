from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Super Copa PDF funcionando!"

@app.route("/gerar-pdf", methods=["POST"])
def gerar_pdf():
    dados = request.get_json()

    return jsonify({
        "status": "ok",
        "dados_recebidos": dados
})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
