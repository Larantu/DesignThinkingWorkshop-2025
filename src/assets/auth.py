from functools import wraps
from flask import request, jsonify
import os
from dotenv import load_dotenv

load_dotenv()

API_KEYS = os.getenv("API_KEY")

def require_api_key(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if request.headers.get("X-API-KEY") in API_KEYS.split(","):
            return func(*args, **kwargs)
        else:
            return jsonify({"status": "Unauthorized"}), 401
    return wrapper