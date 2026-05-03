from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

usuarios = []
carrinho = []

produtos = [
    {"id": 1, "nome": "Esmalte Vermelho", "preco": 10, "imagem": "https://acdn-us.mitiendanube.com/stores/844/547/products/colorama-paixao-0b0ba3ce1e76d323af17543312055114-1024-1024.webp"},
    {"id": 2, "nome": "Esmalte Rosa", "preco": 12, "imagem": "https://ikesaki.vtexassets.com/arquivos/ids/307319-1200-auto?v=638212192715730000&width=1200&height=auto&aspect=true"},
    {"id": 3, "nome": "Lixa de Unha", "preco": 5, "imagem": "https://dw0jruhdg6fis.cloudfront.net/producao/28082110/G/mini-lixa-de-unha.webp"},
    {"id": 4, "nome": "Alicate", "preco": 25, "imagem": "https://images.tcdn.com.br/img/img_prod/678396/alicate_corte_de_unha_ponta_reta_ungueal_577_1_9cb97eb2e8ef4ed3253c5ba3dcf41d3d.jpg"}
]

@app.route("/")
def home():
    return render_template("cadastro.html")

@app.route("/produtos")
def lista_produtos():
    return render_template("produtos.html", produtos=produtos)

@app.route("/carrinho")
def ver_carrinho():
    total = sum(item["preco"] * item["quantidade"] for item in carrinho)
    return render_template("carrinho.html", carrinho=carrinho, total=total)

# 🔥 CORRIGIDO: contador soma quantidade real
@app.route("/contador")
def contador():
    return jsonify({
        "quantidade": sum(item["quantidade"] for item in carrinho)
    })

@app.route("/cadastro", methods=["POST"])
def cadastro():
    dados = request.json
    usuarios.append(dados)
    return jsonify({"mensagem": "Cadastro realizado com sucesso!"})

@app.route("/adicionar", methods=["POST"])
def adicionar():
    produto = request.json

    for item in carrinho:
        if item["id"] == produto["id"]:
            item["quantidade"] += 1
            return jsonify({"mensagem": "Quantidade aumentada"})

    carrinho.append({
        "id": produto["id"],
        "nome": produto["nome"],
        "preco": produto["preco"],
        "imagem": produto.get("imagem", ""),  # 🔥 novo
        "quantidade": 1
    })

    return jsonify({"mensagem": "Produto adicionado!"})

@app.route("/remover", methods=["POST"])
def remover():
    data = request.json
    id_produto = data.get("id")

    global carrinho
    carrinho[:] = [item for item in carrinho if item["id"] != id_produto]

    return jsonify({"mensagem": "Item removido"})

@app.route("/atualizar_quantidade", methods=["POST"])
def atualizar_quantidade():
    data = request.json

    for item in carrinho:
        if item["id"] == data["id"]:
            item["quantidade"] = data["quantidade"]

            if item["quantidade"] <= 0:
                carrinho.remove(item)

            break

    return jsonify({"ok": True})

@app.route("/pagamento")
def pagamento():
    return render_template("pagamento.html")

app.run(debug=True)