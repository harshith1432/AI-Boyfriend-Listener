from flask import Blueprint, jsonify, session
import psycopg2
from psycopg2.extras import RealDictCursor
import os

dashboard_bp = Blueprint('dashboard', __name__)

def get_db():
    return psycopg2.connect(os.getenv("DATABASE_URL"))

@dashboard_bp.route('/stats', methods=['GET'])
def get_stats():
    if 'user_id' not in session:
        return jsonify({"error": "Unauthorized"}), 401

    user_id = session['user_id']
    conn = None
    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Get emotion counts
        cur.execute("""
            SELECT emotion, COUNT(*) as count 
            FROM mood_history 
            WHERE user_id = %s 
            GROUP BY emotion
            ORDER BY count DESC
        """, (user_id,))
        emotion_counts = cur.fetchall()

        # Get recent moods
        cur.execute("""
            SELECT emotion, intensity, timestamp 
            FROM mood_history 
            WHERE user_id = %s 
            ORDER BY timestamp DESC 
            LIMIT 10
        """, (user_id,))
        recent_moods = cur.fetchall()

        return jsonify({
            "emotions": emotion_counts,
            "recent": recent_moods
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if conn:
            cur.close()
            conn.close()
