from flask import Flask, jsonify
from config.firebase_config import init_firebase
from routes.auth_routes import auth_bp
from routes.account_routes import account_bp

def create_app():
    app = Flask(__name__)

    init_firebase()
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(account_bp, url_prefix="/account")

    @app.route("/")
    def index():
        return {"message": "hello from morango-py 🍓"}

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({"error": "Method not allowed."}), 405

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)