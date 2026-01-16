from flask import request, session, jsonify
from db import get_connection
def dashboard():
    if 'user_id' not in session:
        return jsonify({"success": False, "error": "Not logged in"}), 401

    user_id = session['user_id']

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM todos WHERE user_id=%s", (user_id,))
    todos = cur.fetchall()
    cur.close()
    conn.close()
    todos_list = [{"id": t[0], "task": t[1], "completed": t[2]} for t in todos]
    return jsonify({"success": True, "todos": todos_list})

def todo_action():
    if 'user_id' not in session:
        return jsonify({"success": False, "error": "Not logged in"}), 401

    user_id = session['user_id']
    method = request.form.get('_method')

    conn = get_connection()
    cur = conn.cursor()

    try:
        # CREATE
        if not method:
            task = request.form['task']
            cur.execute(
                "INSERT INTO todos (task, user_id) VALUES (%s, %s)",
                (task, user_id)
            )

        # UPDATE TASK
        elif method == 'PUT':
            completed = request.form.get('completed') in ['true', 'True', True]
            cur.execute(
                "UPDATE todos SET task=%s, completed=%s WHERE id=%s AND user_id=%s",
                (request.form['task'], completed, request.form['id'], user_id)
            )

        # MARK COMPLETED
        elif method == 'PATCH':
            cur.execute(
                "UPDATE todos SET completed=%s WHERE id=%s AND user_id=%s",
                (True, request.form['id'], user_id)
            )

        # DELETE
        elif method == 'DELETE':
            cur.execute(
                "DELETE FROM todos WHERE id=%s AND user_id=%s",
                (request.form['id'], user_id)
            )

        conn.commit()
        return jsonify({"success": True})
    except Exception as e:
        conn.rollback()
        return jsonify({"success": False, "error": str(e)}), 400
    finally:
        cur.close()
        conn.close()