from flask import Blueprint, request, jsonify
from firebase_admin import firestore
from routes.auth_routes import firebase_jwt_required

account_bp = Blueprint('account', __name__)

@account_bp.route('/balance', methods=['GET'])
@firebase_jwt_required
def balance():
    user_info = request.user
    uid = user_info.get('uid')
    db = firestore.client()
    user_doc = db.collection('users').document(uid).get()
    if not user_doc.exists:
        return jsonify({"error": "user not found."}), 404
    user_data = user_doc.to_dict()
    balance = user_data.get('account', {}).get('balance', 0.0)
    return jsonify({"balance": balance}), 200

@account_bp.route('/deposit', methods=['POST'])
@firebase_jwt_required
def deposit():
    user_info = request.user
    uid = user_info.get('uid')
    db = firestore.client()
    user_doc = db.collection('users').document(uid).get()
    if not user_doc.exists:
        return jsonify({"error": "user not found."}), 404
    user_data = user_doc.to_dict()
    balance = user_data.get('account', {}).get('balance', 0.0)

    data = request.get_json(silent=True)
    if not data or 'amount' not in data:
        return jsonify({"error": "missing amount field in data"}), 400
    amount = data['amount']
    if not isinstance(amount, (int, float)):
        return jsonify({"error": "invalid amount type"}), 400
    if amount <= 0:
        return jsonify({"error": "amount must be positive"}), 400

    new_balance = balance + amount
    db.collection('users').document(uid).update({
        'account.balance': new_balance
    })
    return jsonify({"status": "balance updated", "balance": new_balance}), 200