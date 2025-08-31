from flask import Flask, request, jsonify

app = Flask(__name__)

#Biblioteca
usuarios = []
user_id = 1

# Criar usuário
@app.route("/users", methods=["POST"])
def criar_usuario():
    global user_id
    dados = request.json
    nome = dados.get("nome")
    email = dados.get("email")
    usuario = {
        "id": user_id, 
        "nome": nome, 
        "email": email
    }
    usuarios.append(usuario)
    user_id += 1
    return jsonify(usuario), 201

# Listar todos
@app.route("/users", methods=["GET"])
def listar_usuarios():
    return jsonify(usuarios), 200

# Buscar por ID
@app.route("/users/<int:uid>", methods=["GET"])
def pegar_usuario(uid):
    for u in usuarios:
        if u["id"] == uid:
            return jsonify(u), 200
    return jsonify({"erro": "Usuário não encontrado"}), 404

# Deletar usuário
@app.route("/users/<int:uid>", methods=["DELETE"])
def deletar_usuario(uid):
    for u in usuarios:
        if u["id"] == uid:
            usuarios.remove(u)
            return jsonify({"mensagem": "Usuário deletado"}), 200
    return jsonify({"erro": "Usuário não encontrado"}), 404

if __name__ == "__main__":
    app.run(debug=True)