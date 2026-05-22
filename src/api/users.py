from src.auth import token_required

import datetime
import jwt
from flask import Blueprint, request, jsonify
from werkzeug.security import check_password_hash
from src.models import db, User
from app import app

users_bp = Blueprint('users_bp', __name__, url_prefix='/users')


# GET ALL USERS
@users_bp.route('/', methods=['GET'])
def get_all_users():
    users = User.query.all()
    result = []

    for user in users:
        result.append({
            'id': user.id,
            'username': user.username
        })

    return jsonify(result), 200


# GET SINGLE USER
@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)

    if not user:
        return jsonify({'error': 'User not found'}), 404

    return jsonify({
        'id': user.id,
        'username': user.username
    }), 200


# CREATE USER (Week 4 version with password hashing)
@users_bp.route('/', methods=['POST'])
def create_user():
    data = request.get_json()

    if not data or 'username' not in data or 'password' not in data:
        return jsonify({'error': 'Username and password are required'}), 400

    new_user = User(username=data['username'])
    new_user.set_password(data['password'])

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        'message': 'User created',
        'id': new_user.id,
        'username': new_user.username
    }), 201


# UPDATE USER
@users_bp.route('/<int:user_id>', methods=['PUT'])
@token_required
def update_user(current_user, user_id):
    data = request.get_json()

    # Only allow the logged-in user to update themselves
    if current_user.id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403

    if not data or 'username' not in data:
        return jsonify({'error': 'Username is required'}), 400

    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    user.username = data['username']
    db.session.commit()

    return jsonify({
        'message': 'User updated',
        'id': user.id,
        'username': user.username
    }), 200


# DELETE USER
@users_bp.route('/<int:user_id>', methods=['DELETE'])
@token_required
def delete_user(current_user, user_id):
    if current_user.id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403

    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    db.session.delete(user)
    db.session.commit()

    return jsonify({'message': 'User deleted'}), 200


# LOGIN ROUTE (Week 4)
@users_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Missing username or password'}), 400

    user = User.query.filter_by(username=username).first()

    if not user or not user.check_password(password):
        return jsonify({'error': 'Invalid credentials'}), 401

    token = jwt.encode(
        {
            'user_id': user.id,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1)
        },
        app.config['SECRET_KEY'],
        algorithm='HS256'
    )

    return jsonify({'token': token}), 200