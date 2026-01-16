from flask import Flask
from core.routes import home
from auth.routes import login, logout
from todo.routes import dashboard, todo_action

app = Flask(__name__)
app.config['SECRET_KEY'] = 'THIS_IS_A_VERY_SECRET_KEY_12345'

# Register routes
app.add_url_rule('/', 'home', home, methods=['GET'])
app.add_url_rule('/login', 'login', login, methods=['POST'])
app.add_url_rule('/logout', 'logout', logout, methods=['POST'])
app.add_url_rule('/dashboard', 'dashboard', dashboard, methods=['GET'])
app.add_url_rule('/todo', 'todo_action', todo_action, methods=['POST'])

if __name__ == "__main__":
    app.run(debug=True)
