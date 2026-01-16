from flask import request, session, jsonify
from db import get_connection

def login():
    username = request.form['username']
    password = request.form['password']

    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id FROM users WHERE username=%s AND password=%s",
        (username, password)
    )
    user = cur.fetchone()
    cur.close()
    conn.close()

    if user:
        session['user_id'] = user[0]
        return jsonify({"success": True, "user_id": user[0]})
    else:
        return jsonify({"success": False, "error": "Invalid username or password"}), 401


def logout():
    session.clear()
    return jsonify({"success": True})