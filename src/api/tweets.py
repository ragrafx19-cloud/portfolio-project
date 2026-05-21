from flask import Blueprint, request, jsonify
from src.models import db, Tweet, User

tweets_bp = Blueprint('tweets_bp', __name__, url_prefix='/tweets')


@tweets_bp.route('/', methods=['GET'])
def get_all_tweets():
    tweets = Tweet.query.all()
    result = []

    for tweet in tweets:
        result.append({
            'id': tweet.id,
            'content': tweet.content,
            'created_at': tweet.created_at.isoformat(),
            'user_id': tweet.user_id
        })

    return jsonify(result), 200


@tweets_bp.route('/<int:tweet_id>', methods=['GET'])
def get_tweet(tweet_id):
    tweet = Tweet.query.get(tweet_id)

    if not tweet:
        return jsonify({'error': 'Tweet not found'}), 404

    return jsonify({
        'id': tweet.id,
        'content': tweet.content,
        'created_at': tweet.created_at.isoformat(),
        'user_id': tweet.user_id
    }), 200


@tweets_bp.route('/', methods=['POST'])
def create_tweet():
    data = request.get_json()

    # Validate input
    if not data or 'content' not in data or 'user_id' not in data:
        return jsonify({'error': 'content and user_id are required'}), 400

    # Check if user exists
    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 404

    # Create tweet
    new_tweet = Tweet(
        content=data['content'],
        user_id=data['user_id']
    )

    db.session.add(new_tweet)
    db.session.commit()

    return jsonify({
        'message': 'Tweet created',
        'id': new_tweet.id,
        'content': new_tweet.content,
        'created_at': new_tweet.created_at.isoformat(),
        'user_id': new_tweet.user_id
    }), 201


@tweets_bp.route('/<int:tweet_id>', methods=['PUT'])
def update_tweet(tweet_id):
    data = request.get_json()

    # Validate input
    if not data or 'content' not in data:
        return jsonify({'error': 'content is required'}), 400

    # Find tweet
    tweet = Tweet.query.get(tweet_id)
    if not tweet:
        return jsonify({'error': 'Tweet not found'}), 404

    # Update tweet
    tweet.content = data['content']
    db.session.commit()

    return jsonify({
        'message': 'Tweet updated',
        'id': tweet.id,
        'content': tweet.content,
        'created_at': tweet.created_at.isoformat(),
        'user_id': tweet.user_id
    }), 200


@tweets_bp.route('/<int:tweet_id>', methods=['DELETE'])
def delete_tweet(tweet_id):
    tweet = Tweet.query.get(tweet_id)

    if not tweet:
        return jsonify({'error': 'Tweet not found'}), 404

    db.session.delete(tweet)
    db.session.commit()

    return jsonify({'message': 'Tweet deleted'}), 200


@tweets_bp.route('/<int:tweet_id>/like', methods=['POST'])
def like_tweet(tweet_id):
    data = request.get_json()

    if not data or 'user_id' not in data:
        return jsonify({'error': 'user_id is required'}), 400

    tweet = Tweet.query.get(tweet_id)
    if not tweet:
        return jsonify({'error': 'Tweet not found'}), 404

    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 404

    # Prevent duplicate likes
    if user in tweet.liking_users:
        return jsonify({'message': 'Already liked'}), 200

    tweet.liking_users.append(user)
    db.session.commit()

    return jsonify({'message': 'Tweet liked'}), 201


@tweets_bp.route('/<int:tweet_id>/like', methods=['DELETE'])
def unlike_tweet(tweet_id):
    data = request.get_json()

    if not data or 'user_id' not in data:
        return jsonify({'error': 'user_id is required'}), 400

    tweet = Tweet.query.get(tweet_id)
    if not tweet:
        return jsonify({'error': 'Tweet not found'}), 404

    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 404

    # If the user hasn't liked the tweet, nothing to remove
    if user not in tweet.liking_users:
        return jsonify({'message': 'Not liked yet'}), 200

    tweet.liking_users.remove(user)
    db.session.commit()

    return jsonify({'message': 'Tweet unliked'}), 200