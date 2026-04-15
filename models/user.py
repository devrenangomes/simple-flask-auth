from database import db 
from flask_login import UserMixin
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(255), nullable = False, unique = True)
    password = db.Column(db.String(255), nullable = False,)
    role = db.Column(db.String(255), nullable = False, default = "user")


# primary_key = primeiro item da coluna (único)
# nullable = input obrigatório ou não
# unique = valor único