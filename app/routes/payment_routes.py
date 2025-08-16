from flask import Blueprint, request, jsonify
from firebase_admin import auth, firestore
from functools import wraps
import requests

payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/transfer', methods=['POST'])
def transfer():
    data = request.get_json()
    # todo