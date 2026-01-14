from flask import Flask, render_template, request, redirect, session
from db import get_connection

app = Flask(__name__)
app.config['SECRET_KEY'] = 'THIS_IS_A_VERY_SECRET_KEY_12345'


# ---------------- HOME / LOGIN PAGE ----------------
@app.route('/', methods=['GET'])
def home():
    return render_template('login.html')


# ---------------- LOGIN ----------------
@app.route('/login', methods=['POST'])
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
        return redirect('/dashboard')
    else:
        return "Invalid username or password"


# ---------------- DASHBOARD ----------------
@app.route('/dashboard', methods=['GET'])
def dashboard():
    if 'user_id' not in session:
        return redirect('/')

    user_id = session['user_id']

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM todos WHERE user_id=%s", (user_id,))
    todos = cur.fetchall()
    cur.close()
    conn.close()

    return render_template('index.html', todos=todos)


# ---------------- TODO CRUD ----------------
@app.route('/todo', methods=['POST'])
def todo_action():
    if 'user_id' not in session:
        return redirect('/')

    user_id = session['user_id']
    method = request.form.get('_method')

    conn = get_connection()
    cur = conn.cursor()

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
    cur.close()
    conn.close()

    return redirect('/dashboard')


# ---------------- LOGOUT ----------------
@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)
