from flask import jsonify
def home():
    return jsonify({"message": "Todo List API",
    "endpoints": ["/login", "/dashboard", "/todo", "/logout"]})