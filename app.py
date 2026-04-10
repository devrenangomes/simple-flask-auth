from flask import Flask, request, jsonify
from database import db
from models.user import User
from flask_login import LoginManager


app = Flask(__name__)
app.config['SECRET_KEY'] = 'MY_SECRET_KEY'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

login_manager = LoginManager()
login_manager.init_app(app)
db.init_app(app)

@app.route('/login', methods = ['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if username and password:
        #login
        pass
    
    return jsonify({'message: credenciais inválidas'}), 400

@app.route('/', methods = ['GET'])
def hello_world():
    return 'Hello World'

if __name__ == '__main__':
    app.run(debug = True)
