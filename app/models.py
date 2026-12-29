from app import db, login_manager
from datetime import datetime
from flask_login import UserMixin

#verifical qual foi o usuario que vai ser logado
@login_manager.user_loader
def load_user(id):
    return User.query.get(id)


#cria a tabela que vai ser usada de usuario
class User(db.Model, UserMixin):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.DateTime, default=datetime.now())
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    password = db.Column(db.String, nullable=False)