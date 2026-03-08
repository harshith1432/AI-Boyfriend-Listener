from flask import Blueprint, request, jsonify, session, render_template, redirect
import bcrypt
import psycopg2
from psycopg2.extras import RealDictCursor
import os

auth_bp = Blueprint('auth', __name__)

def get_db():
    return psycopg2.connect(os.getenv("DATABASE_URL"))

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    
    data = request.json if request.is_json else request.form
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    if not username or not email or not password:
        return jsonify({"error": "Missing fields"}), 400

    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    conn = None
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s) RETURNING id",
            (username, email, hashed)
        )
        user_id = cur.fetchone()[0]
        conn.commit()
        
        # Auto login after register
        session['user_id'] = user_id
        session['username'] = username
        
        if request.is_json:
            return jsonify({"message": "User registered successfully", "user_id": user_id}), 201
        return redirect('/')
    except psycopg2.errors.UniqueViolation:
        if conn:
            conn.rollback()
        return jsonify({"error": "Username or email already exists"}), 409
    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cur.close()
            conn.close()

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
        
    data = request.json if request.is_json else request.form
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Missing fields"}), 400

    conn = None
    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT id, username, password_hash FROM users WHERE email = %s", (email,))
        user = cur.fetchone()

        if user and bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
            session['user_id'] = user['id']
            session['username'] = user['username']
            
            # Record session
            cur.execute(
                "INSERT INTO sessions (session_id, user_id) VALUES (%s, %s)",
                (os.urandom(16).hex(), user['id'])
            )
            conn.commit()
            
            if request.is_json:
                return jsonify({"message": "Login successful", "username": user['username']}), 200
            return redirect('/')
        else:
            return jsonify({"error": "Invalid email or password"}), 401
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cur.close()
            conn.close()

@auth_bp.route('/logout', methods=['GET', 'POST'])
def logout():
    session.clear()
    return redirect('/')

@auth_bp.route('/me', methods=['GET'])
def get_me():
    if 'user_id' not in session:
        return jsonify({"error": "Not authenticated"}), 401
    return jsonify({"user_id": session['user_id'], "username": session['username']}), 200
