from flask_wtf import FlaskForm
from wtforms import EmailField, StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length

from app.models import User
from app import db, bcrypt


class CadastroForm(FlaskForm):
    name = StringField('Nome', validators=[
        DataRequired(message='O nome é obrigatório')])
    email = EmailField('E-mail', validators=[
        DataRequired(message='O e-mail é obrigatório')])
    password = PasswordField('Senha', validators=[
        DataRequired(message='A senha é obrigatória'), Length(min=8)])
    confirm_password = PasswordField('Confirmar senha', validators=[
        DataRequired(message='Confirme sua senha'),
        EqualTo('password', message='As senhas não são iguais')])
    submitbtn = SubmitField('Cadastrar')

    def save(self):
        senha = bcrypt.generate_password_hash(self.password.data.encode('utf-8'))

        user = User(
            name=self.name.data,
            email=self.email.data.strip().lower(),
            password=senha
        )

        db.session.add(user)
        db.session.commit()

        return user


class SignInForm(FlaskForm):
    email = EmailField('E-mail', validators=[
        DataRequired(message='O e-mail é obrigatório')])
    
    password = PasswordField('Senha', validators=[
        DataRequired(message='A senha é obrigatória')])
    
    submitbtn = SubmitField('Entrar')
    
    def login(self):
        user = User.query.filter_by(email=self.email.data.strip().lower()).first()

        if user and bcrypt.check_password_hash(
            user.password,
            self.password.data.encode('utf-8')
        ):
            return user

        return None
        

    