from flask import Flask, jsonify, request
from flask_cors import CORS

from Dados.dados import (
    acervo_livros,
    isbns_cadastrados,
    generos_aceitos,
    estados_aceitos
)

from Dados.acervo import carregar_acervo, salvar_acervo


app = Flask(__name__)
CORS(app)

# Carregar os livros já salvos
acervo_livros.extend(carregar_acervo())

# Atualizar os ISBNs cadastrados
for livro in acervo_livros:
    isbns_cadastrados.add(livro["isbn"])

# Consultar todos os livros
@app.route("/livros", methods=["GET"])
def listar_livros_api():
    return jsonify(acervo_livros)

# Consultar opções de cadastro
@app.route("/opcoes", methods=["GET"])
def consultar_opcoes():
    return jsonify({
        "generos": generos_aceitos,
        "estados": estados_aceitos
    })
# Cadastrar um novo livro
@app.route("/livros", methods=["POST"])
def cadastrar_livro_api():

    dados = request.get_json()

    titulo = dados.get("titulo", "").strip()
    autor = dados.get("autor", "").strip()
    isbn = dados.get("isbn", "").strip()
    genero = dados.get("genero")
    estado = dados.get("estado")
    preco = dados.get("preco")
    quantidade = dados.get("quantidade")

    # Validar título e autor
    if not titulo or not autor:
        return jsonify({"erro": "Título e autor são obrigatórios."}), 400

    # Validar ISBN
    if not isbn.isdigit() or len(isbn) != 13:
        return jsonify({"erro": "O ISBN deve possuir 13 números."}), 400

    if isbn in isbns_cadastrados:
        return jsonify({"erro": "Este ISBN já está cadastrado."}), 400

    # Validar gênero e estado
    if genero not in generos_aceitos:
        return jsonify({"erro": "Gênero inválido."}), 400

    if estado not in estados_aceitos:
        return jsonify({"erro": "Estado de conservação inválido."}), 400

    # Validar preço
    try:
        preco = float(preco)

        if preco <= 0:
            return jsonify({"erro": "O preço deve ser maior que zero."}), 400

    except (ValueError, TypeError):
        return jsonify({"erro": "Preço inválido."}), 400

    # Validar quantidade
    try:
        if isinstance(quantidade, bool):
            raise ValueError

        quantidade = int(quantidade)

        if quantidade < 0:
            return jsonify({"erro": "A quantidade não pode ser negativa."}), 400

    except (ValueError, TypeError):
        return jsonify({"erro": "Quantidade inválida."}), 400

    # Gerar código automaticamente
    if acervo_livros:
        codigo = max(livro["codigo"] for livro in acervo_livros) + 1
    else:
        codigo = 1

    # Criar livro
    novo_livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "genero": genero,
        "estado": estado,
        "preco": preco,
        "quantidade": quantidade
    }

    acervo_livros.append(novo_livro)
    isbns_cadastrados.add(isbn)

    salvar_acervo(acervo_livros)

    return jsonify({
        "mensagem": "Livro cadastrado com sucesso!",
        "livro": novo_livro
    }), 201


# Editar um livro cadastrado
@app.route("/livros/<int:codigo>", methods=["PUT"])
def editar_livro_api(codigo):

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos."}), 400

    # Procurar o livro pelo código
    livro = next(
        (livro for livro in acervo_livros if livro["codigo"] == codigo),
        None
    )

    if livro is None:
        return jsonify({"erro": "Livro não encontrado."}), 404

    titulo = str(dados.get("titulo") or "").strip()
    autor = str(dados.get("autor") or "").strip()
    isbn = str(dados.get("isbn") or "").strip()
    genero = dados.get("genero")
    estado = dados.get("estado")
    preco = dados.get("preco")
    quantidade = dados.get("quantidade")

    # Validar título e autor
    if not titulo or not autor:
        return jsonify({"erro": "Título e autor são obrigatórios."}), 400

    # Validar ISBN
    if not isbn.isdigit() or len(isbn) != 13:
        return jsonify({"erro": "O ISBN deve possuir 13 números."}), 400

    # Verificar se outro livro já utiliza esse ISBN
    for outro_livro in acervo_livros:
        if outro_livro["isbn"] == isbn and outro_livro["codigo"] != codigo:
            return jsonify({"erro": "Este ISBN já está cadastrado em outro livro."}), 400

    # Validar gênero e estado
    if genero not in generos_aceitos:
        return jsonify({"erro": "Gênero inválido."}), 400

    if estado not in estados_aceitos:
        return jsonify({"erro": "Estado de conservação inválido."}), 400

    # Validar preço
    try:
        if isinstance(preco, bool):
            raise ValueError

        preco = float(preco)

        if preco <= 0:
            return jsonify({"erro": "O preço deve ser maior que zero."}), 400

    except (ValueError, TypeError):
        return jsonify({"erro": "Preço inválido."}), 400

    # Validar quantidade
    try:
        if isinstance(quantidade, bool):
            raise ValueError

        quantidade = int(quantidade)

        if quantidade < 0:
            return jsonify({"erro": "A quantidade não pode ser negativa."}), 400

    except (ValueError, TypeError):
        return jsonify({"erro": "Quantidade inválida."}), 400

    # Atualizar os dados do livro
    isbn_antigo = livro["isbn"]

    livro["titulo"] = titulo
    livro["autor"] = autor
    livro["isbn"] = isbn
    livro["genero"] = genero
    livro["estado"] = estado
    livro["preco"] = preco
    livro["quantidade"] = quantidade

    # Atualizar os ISBNs cadastrados
    isbns_cadastrados.discard(isbn_antigo)
    isbns_cadastrados.add(isbn)

    # Salvar as alterações no arquivo
    salvar_acervo(acervo_livros)

    return jsonify({
        "mensagem": "Livro atualizado com sucesso!",
        "livro": livro
    }), 200


# Excluir um livro cadastrado
@app.route("/livros/<int:codigo>", methods=["DELETE"])
def excluir_livro_api(codigo):

    # Procurar o livro pelo código
    livro_encontrado = next(
        (livro for livro in acervo_livros if livro["codigo"] == codigo),
        None
    )

    if livro_encontrado is None:
        return jsonify({"erro": "Livro não encontrado."}), 404

    # Guardar o ISBN antes de excluir
    isbn = livro_encontrado["isbn"]

    # Remover o livro do acervo
    acervo_livros.remove(livro_encontrado)

    # Atualizar os ISBNs cadastrados
    isbns_cadastrados.discard(isbn)

    # Salvar as alterações
    salvar_acervo(acervo_livros)

    return jsonify({
        "mensagem": "Livro excluído com sucesso!"
    }), 200

print(app.url_map)
# Iniciar o servidor da API
if __name__ == "__main__":
    app.run(debug=True, port=5000)
    