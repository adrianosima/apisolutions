from app import app, bcrypt, db

from flask import redirect, render_template, request, url_for, jsonify

from flask_login import login_user,logout_user, current_user

from email_validator import EmailNotValidError, validate_email

from app.models import User


@app.route('/', methods=['GET', 'POST'])
def home():
    
    return render_template('index.html')


@app.post("/api/auth/register")
def register():
    if not request.is_json:
        return jsonify({"error": "Envie os dados no formato JSON."}), 415
    
    #recebe os dados e transforma em um obj. 
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"error": "O corpo da requisição deve ser um objeto JSON."}), 400

    nome = dados.get("name", dados.get("nome"))
    email = dados.get("email")
    senha = dados.get("password")
    confirmar_senha = dados.get("confirm_password")

    if not all(isinstance(value, str) for value in (nome, email, senha)):
        return jsonify({"error": "Nome, e-mail e senha são obrigatórios."}), 400

    nome = nome.strip()
    email = email.strip().lower()
    
    if not nome or not email or not senha.strip():
        return jsonify({"error": "Nome, e-mail e senha são obrigatórios."}), 400

    try:
        email = validate_email(email, check_deliverability=False).email
        
    except EmailNotValidError:
        return jsonify({"error": "Informe um e-mail válido."}), 400

    if len(senha) < 8:
        return jsonify({"error": "A senha deve ter pelo menos 8 caracteres."}), 400
    
    if len(senha.encode("utf-8")) > 72:
        return jsonify({"error": "A senha não pode ultrapassar 72 bytes."}), 400
    
    if confirmar_senha is not None and confirmar_senha != senha:
        return jsonify({"error": "As senhas não são iguais."}), 400

    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Este e-mail já está cadastrado."}), 409

    user = User(
        name=nome,
        email=email,
        password=bcrypt.generate_password_hash(senha.encode("utf-8")),
    )
    db.session.add(user)
    db.session.commit()

    login_user(user, remember=True)
    
    return jsonify({
        "message": "Cadastro realizado com sucesso.",
        "user": {"id": user.id, "name": user.name, "email": user.email},
    }), 201


@app.post("/api/auth/login")
def login():
    if not request.is_json:
        return jsonify({"error": "Envie os dados no formato JSON."}), 415

    dados = request.get_json(silent=True)
    if not isinstance(dados, dict):
        return jsonify({"error": "O corpo da requisição deve ser um objeto JSON."}), 400

    email = dados.get("email")
    senha = dados.get("password")
    
    if not isinstance(email, str) or not isinstance(senha, str):
        return jsonify({"error": "E-mail e senha são obrigatórios."}), 400

    email = email.strip().lower()
    
    if not email or not senha:
        return jsonify({"error": "E-mail e senha são obrigatórios."}), 400
    
    if len(senha.encode("utf-8")) > 72:
        return jsonify({"error": "A senha não pode ultrapassar 72 bytes."}), 400

    user = User.query.filter_by(email=email).first()
    
    if not user or not bcrypt.check_password_hash(
        user.password, senha.encode("utf-8")
    ):
        return jsonify({"error": "E-mail ou senha incorretos."}), 401

    login_user(user, remember=dados.get("remember") is True)
    
    return jsonify({
        "message": "Login realizado com sucesso.",
        "user": {"id": user.id, "name": user.name, "email": user.email},
    }), 200


@app.post("/api/auth/logout")
def logout():
    logout_user()
    return "", 204 
