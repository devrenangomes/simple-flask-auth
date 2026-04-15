# ──────────────────────────────────────────────
#  Importações
# ──────────────────────────────────────────────

from flask import Flask, request, jsonify
from database import db
from models.user import User
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
import bcrypt

# ──────────────────────────────────────────────
#  Configuração da aplicação
# ──────────────────────────────────────────────

app = Flask(__name__)

# Chave secreta usada para assinar a sessão do Flask
app.config['SECRET_KEY'] = 'MY_SECRET_KEY'

# URI do banco de dados SQLite (arquivo gerado automaticamente na pasta instance/)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://admin:admin123@127.0.0.1:3306/flask-crud'


# ──────────────────────────────────────────────
#  Configuração do Flask-Login
# ──────────────────────────────────────────────

login_manager = LoginManager()
login_manager.init_app(app)

# Inicializa o banco de dados com o contexto da aplicação
db.init_app(app)

# Define a rota para onde usuários não autenticados serão redirecionados
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    """Callback do Flask-Login: carrega o usuário a partir do ID armazenado na sessão."""
    return User.query.get(user_id)


# ──────────────────────────────────────────────
#  Autenticação
# ──────────────────────────────────────────────

@app.route('/login', methods=['POST'])
def login():
    """
    Autentica o usuário com base em username e password.
    Espera um JSON com os campos: { "username": "...", "password": "..." }
    """
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if username and password:
        user = User.query.filter_by(username=username).first()

        # Verifica se o usuário existe e se a senha confere
        if user and bcrypt.checkpw(str.encode(password), str.encode(user.password)):
            login_user(user)
            return jsonify({'message': 'Autenticação realizada com sucesso'})

    return jsonify({'message': 'credenciais inválidas'}), 400


@app.route("/logout", methods=["GET"])
@login_required
def logout():
    """Encerra a sessão do usuário autenticado."""
    logout_user()
    return jsonify({"message": "logout realizado com sucesso!"})


# ──────────────────────────────────────────────
#  CRUD de Usuários
# ──────────────────────────────────────────────

@app.route("/user", methods=['POST'])
def create_user():
    """
    Cria um novo usuário no banco de dados.
    Espera um JSON com os campos: { "username": "...", "password": "..." }
    """
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username and password:
        hashed_password = bcrypt.hashpw(str.encode(password), bcrypt.gensalt())
        user = User(username = username, password = hashed_password)
        db.session.add(user)
        db.session.commit()
        return jsonify({"message": "usuário cadastrado com sucesso"})

    return jsonify({"message": "dados inválidos"}), 401


@app.route("/user/<int:user_id>", methods=["GET"])
@login_required
def read_user(user_id):
    """Retorna os dados de um usuário pelo ID. Requer autenticação."""
    user = User.query.get(user_id)

    if user:
        return {"username": user.username}

    return jsonify({"message": "usuário não encontrado."}), 404


@app.route("/user/<int:user_id>", methods=["PUT"])
@login_required
def update_user(user_id):
    """
    Atualiza a senha de um usuário pelo ID. Requer autenticação.
    Espera um JSON com o campo: { "password": "..." }
    """

    if user_id != current_user.id and current_user.role == "user":
        return jsonify({"message": "operação não permitida"}), 403
    
    user = User.query.get(user_id)
    data = request.json
    password = data.get("password")

    if user and password:
        user.password = password
        db.session.commit()
        return jsonify({"message": "usuário atualizado com sucesso"})

    return jsonify({"message": "dados não encontrados."}), 404


@app.route("/user/<int:user_id>", methods=["DELETE"])
@login_required
def delete_user(user_id):
    """
    Deleta um usuário pelo ID. Requer autenticação.
    Não é permitido deletar o próprio usuário autenticado.
    """
    user = User.query.get(user_id)

    # Impede que o usuário autenticado delete a si mesmo
    if user_id == current_user.id:
        return jsonify({"message": "deleção não permitida"}), 403

    if user and current_user.role == "admin":
        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": "usuário deletado com sucesso"})

    return jsonify({"message": "usuário não encontrado."}), 404


# ──────────────────────────────────────────────
#  Rota de teste
# ──────────────────────────────────────────────

@app.route('/', methods=['GET'])
def hello_world():
    """Rota raiz para verificar se o servidor está no ar."""
    return 'Hello World'


# ──────────────────────────────────────────────
#  Ponto de entrada
# ──────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True)
