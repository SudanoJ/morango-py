from flask import Blueprint, request, jsonify
from firebase_admin import auth, firestore
from functools import wraps
import requests
import os

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "invalid content"}), 400
    if not 'email' in data or not 'password' in data or not 'name' in data:
        return jsonify({"error": "missing email, password or name fields in data"}), 400
    try:
        user_record = auth.create_user(
            email=data['email'],
            password=data['password'],
            display_name=data['name']
        )
        db = firestore.client()
        import random
        account_number = str(random.randint(10**7, 10**8 - 1)) # string porque se por um milagre gerar 00000001 ele salva os zeros a esquerda
        user_data = {
            'uid': user_record.uid,
            'email': user_record.email,
            'name': user_record.display_name,
            'account': {
                'balance': 0.0,
                'number': account_number
            }
        }
        db.collection('users').document(user_record.uid).set({
            **user_data,
            'created_at': firestore.SERVER_TIMESTAMP
        })
        return jsonify({"message": "user registered", "user": user_data}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "invalid content"}), 400

    if not 'email' in data or not 'password' in data:
        return jsonify({"error": "missing email or password fields in data"}), 400

    FIREBASE_API_KEY = os.getenv("FIREBASE_API_KEY")
    try:
        payload = {
            "email": data["email"],
            "password": data["password"],
            "returnSecureToken": True
        }
        resp = requests.post(
            f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_API_KEY}",
            json=payload
        )
        if resp.status_code != 200:
            return jsonify({"error": resp.json().get("error", {}).get("message", "Login failed")}), 401
        result = resp.json()
        return jsonify({
            "message": "Login realizado!",
            "idToken": result["idToken"],
            "refreshToken": result["refreshToken"],
            "expiresIn": result["expiresIn"],
            "localId": result["localId"]
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    # não é o melhor jeito de fazer isso mas por enquanto serve


def firebase_jwt_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization', None)
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({"error": "Unauthorized JWT Token."}), 401
        token = auth_header.split(' ')[1]
        try:
            decoded_token = auth.verify_id_token(token)
            request.user = decoded_token
        except Exception as e:
            return jsonify({"error": f"Invalid Token: {str(e)}"}), 401
        return f(*args, **kwargs)
    return decorated

# Rota protegida /me
@auth_bp.route('/me', methods=['GET'])
@firebase_jwt_required
def me():
    user_info = request.user
    return jsonify({"message": "Valid JWT Token!", "user": user_info}), 200

# Rota para logout (revogar tokens do usuário)
@auth_bp.route('/logout', methods=['POST'])
def logout():
    data = request.get_json(silent=True)
    if not data or 'uid' not in data:
        return jsonify({"error": "missing uid field in data"}), 400
    try:
        auth.revoke_refresh_tokens(data['uid'])
        return jsonify({"message": "Tokens revogados para o usuário."}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400