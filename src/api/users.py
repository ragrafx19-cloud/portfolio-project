from flask import Blueprint, request, jsonify
from src.models import db, User

users_bp = Blueprint('users_bp', __name__, url_prefix='/users')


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


@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)

    if not user:
        return jsonify({'error': 'User not found'}), 404

    return jsonify({
        'id': user.id,
        'username': user.username
    }), 200


@users_bp.route('/', methods=['POST'])
def create_user():
    data = request.get_json()

    # Validate input
    if not data or 'username' not in data:
        return jsonify({'error': 'Username is required'}), 400

    # Create new user
    new_user = User(username=data['username'])
    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        'message': 'User created',
        'id': new_user.id,
        'username': new_user.username
    }), 201

@users_bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()

    # Validate input
    if not data or 'username' not in data:
        return jsonify({'error': 'Username is required'}), 400

    # Find user
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    # Update user
    user.username = data['username']
    db.session.commit()

    return jsonify({
        'message': 'User updated',
        'id': user.id,
        'username': user.username
    }), 200


@users_bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get(user_id)

    if not user:
        return jsonify({'error': 'User not found'}), 404

    db.session.delete(user)
    db.session.commit()

    return jsonify({'message': 'User deleted'}), 200