import os
from flask import Flask, jsonify, request, session, render_template
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "fallback-secret-key-for-dev")

def get_db_connection():
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))
    return conn

# Import routes later to avoid circular imports
import routes.auth as auth_routes
import routes.api as api_routes
import routes.dashboard as dashboard_routes

# Register blueprints
app.register_blueprint(auth_routes.auth_bp, url_prefix='/auth')
app.register_blueprint(api_routes.api_bp, url_prefix='/api')
app.register_blueprint(dashboard_routes.dashboard_bp, url_prefix='/dashboard')

@app.route('/')
def index():
    if 'user_id' in session:
        return render_template('chat.html')
    return render_template('index.html')

@app.route('/settings')
def settings():
    if 'user_id' not in session:
        return render_template('login.html', error="Please log in first")
    return render_template('settings.html')

if __name__ == '__main__':
    # Ensure templates and static folders exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    app.run(debug=True, port=5000)
