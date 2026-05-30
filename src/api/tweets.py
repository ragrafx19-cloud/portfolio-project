from src.auth import token_required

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
@token_required
def create_tweet(current_user):
    data = request.get_json()

    if not data or 'content' not in data:
        return jsonify({'error': 'Content is required'}), 400

    new_tweet = Tweet(
        content=data['content'],
        user_id=current_user.id
    )

    db.session.add(new_tweet)
    db.session.commit()

    return jsonify({'message': 'Tweet created'}), 201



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
@token_required
def delete_tweet(current_user, tweet_id):
    tweet = Tweet.query.get(tweet_id)

    if not tweet:
        return jsonify({'error': 'Tweet not found'}), 404

    if tweet.user_id != current_user.id:
        return jsonify({'error': 'Unauthorized'}), 403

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

from flask import request, jsonify

@api.route('/tweets/search')
def search_tweets():
    query = request.args.get('q', '').lower()

    cur = conn.cursor()
    cur.execute("""
        SELECT id, content, user_id, created_at
        FROM tweets
        WHERE LOWER(content) LIKE %s
    """, (f"%{query}%",))

    results = cur.fetchall()
    return jsonify(results)