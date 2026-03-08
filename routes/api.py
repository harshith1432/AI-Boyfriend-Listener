from flask import Blueprint, request, jsonify, session
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from services.ai_service import generate_boyfriend_response, detect_emotion

api_bp = Blueprint('api', __name__)

def get_db():
    return psycopg2.connect(os.getenv("DATABASE_URL"))

@api_bp.route('/chat', methods=['POST'])
def chat():
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401

    user_id = session['user_id']
    data = request.json
    user_message = data.get('message')
    personality = data.get('personality', 'Soft Listener')

    if not user_message:
        return jsonify({"error": "Message is required"}), 400

    conn = None
    try:
        # Detect emotion
        emotion_data = detect_emotion(user_message)
        primary_emotion = emotion_data.get('emotion', 'Neutral')
        intensity = emotion_data.get('intensity', 5)

        # Generate response
        ai_response = generate_boyfriend_response(user_message, personality, primary_emotion)

        conn = get_db()
        cur = conn.cursor()

        # Save message
        cur.execute(
            "INSERT INTO messages (user_id, message, ai_response, emotion) VALUES (%s, %s, %s, %s) RETURNING id, timestamp",
            (user_id, user_message, ai_response, primary_emotion)
        )
        msg_result = cur.fetchone()

        # Save mood history
        cur.execute(
            "INSERT INTO mood_history (user_id, emotion, intensity) VALUES (%s, %s, %s)",
            (user_id, primary_emotion, intensity)
        )

        conn.commit()

        return jsonify({
            "response": ai_response,
            "emotion": primary_emotion,
            "intensity": intensity,
            "message_id": msg_result[0],
            "timestamp": msg_result[1]
        }), 200

    except Exception as e:
        if conn:
            conn.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cur.close()
            conn.close()

@api_bp.route('/history', methods=['GET'])
def get_history():
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401

    user_id = session['user_id']
    page = int(request.args.get('page', 1))
    limit = 50
    offset = (page - 1) * limit

    conn = None
    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        cur.execute("""
            SELECT * FROM messages 
            WHERE user_id = %s 
            ORDER BY timestamp DESC 
            LIMIT %s OFFSET %s
        """, (user_id, limit, offset))
        messages = cur.fetchall()

        # Reverse to show chronological order for UI
        messages.reverse()
        return jsonify({"messages": messages}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cur.close()
            conn.close()
