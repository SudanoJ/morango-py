import firebase_admin
from firebase_admin import credentials
import os

FIREBASE_CREDENTIALS = os.getenv("FIREBASE_CREDENTIALS", "config/firebase-service-account.json")

firebase_app = None

def init_firebase():
    global firebase_app
    if not firebase_app:
        cred = credentials.Certificate(FIREBASE_CREDENTIALS)
        firebase_app = firebase_admin.initialize_app(cred)
    return firebase_app
