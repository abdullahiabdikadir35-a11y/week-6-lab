from flask import request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .models import User
from . import db

def register_auth_routes(app):

    # ---------------- SIGNUP ----------------
    @app.route('/signup', methods=['POST'])
    def signup():
        data = request.get_json()

        if User.query.filter_by(username=data['username']).first():
            return {"error": "User already exists"}, 400

        user = User(username=data['username'])
        user.set_password(data['password'])

        db.session.add(user)
        db.session.commit()

        return {"message": "User created"}, 201

    # ---------------- LOGIN ----------------
    @app.route('/login', methods=['POST'])
    def login():
        data = request.get_json()

        user = User.query.filter_by(username=data['username']).first()

        if not user or not user.check_password(data['password']):
            return {"error": "Invalid credentials"}, 401

        token = create_access_token(identity=str(user.id))
        return jsonify({
                  "access_token": token
            }), 200

    # ---------------- ME ----------------
    @app.route('/me', methods=['GET'])
    @jwt_required()
    def me():
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)

        return jsonify({"id": user.id, "username": user.username}), 200