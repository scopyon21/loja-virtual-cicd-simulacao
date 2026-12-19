from flask import Flask, jsonify

app = Flask(__name__)
PRODUTOS = [
    {"id": 1, "nome": "Brownie tradicional", "preco": 12.0},
    {"id": 2, "nome": "Brownie com nozes", "preco": 15.0},
]

@app.get("/")
def home():
    return "<h1>Loja Virtual — Simulação CI/CD</h1><p>Ambiente de estudo. Nenhuma venda real.</p>"

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/produtos")
def produtos():
    return jsonify(PRODUTOS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
