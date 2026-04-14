from flask import Flask, request, jsonify
from database import db
from models.user import User
from flask_login import LoginManager, login_user, logout_user, login_required, current_user


app = Flask(__name__)
app.config['SECRET_KEY'] = 'MY_SECRET_KEY'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

login_manager = LoginManager()
login_manager.init_app(app)
db.init_app(app)

login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

@app.route('/login', methods = ['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if username and password:
        user = User.query.filter_by(username = username).first()
        if user and user.password == password:
            login_user(user)
            return jsonify({'message': 'Autenticação realizada com sucesso'})

    return jsonify({'message': 'credenciais inválidas'}), 400

@app.route("/logout", methods = ["GET"])
@login_required
def logout():
    logout_user()
    return jsonify({"message": "logout realizado com sucesso!"})

@app.route("/user", methods = ['POST'])
def create_user():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username and password:
        user = User(username = username, password = password)
        db.session.add(user)
        db.session.commit()
        return jsonify({"message": "usuário cadastrado com sucesso"})
    
    return jsonify({"message": "dados inválidos"}), 401

@app.route("/user/<int:user_id>", methods = ["GET"])
@login_required
def read_user(user_id):
    user = User.query.get(user_id)

    if user:
        return {"username": user.username}

    return jsonify({"message": "usuário não encontrado."}), 404

@app.route("/user/<int:user_id>", methods = ["PUT"])
@login_required
def update_user(user_id):
    user = User.query.get(user_id)
    data = request.json
    password = data.get("password")

    if user and password:
        user.password = password
        db.session.commit()
        return jsonify({"message": "usuário atualizado com sucesso"})

    return jsonify({"message": "dados não encontrados."}), 404

@app.route("/user/<int:user_id>", methods = ["DELETE"])
@login_required
def delete_user(user_id):
    user = User.query.get(user_id) 

    if user_id == current_user.id:
        return jsonify({"message": "deleção não permitida"}), 403
    
    if user:
        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": "usuário deletado com sucesso"})

    return jsonify({"message": "usuário não encontrado."}), 404

@app.route('/', methods = ['GET'])
def hello_world():
    return 'Hello World'

if __name__ == '__main__':
    app.run(debug = True)
    
