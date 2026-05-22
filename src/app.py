from src.api.users import users_bp
from src.api.tweets import tweets_bp

app.register_blueprint(users_bp)
app.register_blueprint(tweets_bp)