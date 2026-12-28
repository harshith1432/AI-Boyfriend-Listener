# VENTIFY - AI Boyfriend Listener 💖

[![CI](https://github.com/harshith1432/AI-Boyfriend-Listener/actions/workflows/ci.yml/badge.svg)](https://github.com/harshith1432/AI-Boyfriend-Listener/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![Python](https://img.shields.io/badge/python-3.12-blue.svg)

**VENTIFY** is a compassionate, emotional venting platform designed for relationship stress, overthinking, and anxiety. It acts as a calm emotional companion (an AI Boyfriend) that listens via text or voice, understands your emotions, and responds with deep empathy to help you calm down.

![VENTIFY Banner](https://via.placeholder.com/800x300.png?text=VENTIFY+-+AI+Boyfriend+Listener) *(add real screenshot later)*

## 🌟 Core Features

- **Empathetic AI Boyfriend**: Powered by Hugging Face (`HuggingFaceH4/zephyr-7b-beta`), the AI responds naturally in 4 different personalities: Soft Listener, Funny Boyfriend, Strict Honest Partner, and Motivational Partner.
- **Emotion Detection**: The AI analyzes your message to detect the primary emotion (Anger, Sadness, Overthinking, Loneliness, Joy, etc.) and an intensity score, adapting its response to your state of mind.
- **Voice Venting**: Click the microphone to speak your mind using the Web Speech API. The AI will respond in both text and a calming voice (Text-to-Speech).
- **Mood Analytics Dashboard**: Understand your emotional patterns over time with beautiful `Chart.js` visual distributions and intensity trend lines.
- **Vent Timer**: A built-in 2-minute timer to let you release your thoughts uninterrupted, ending with a grounding prompt from your AI companion.
- **Beautiful UI/UX**: Built with a modern, responsive Glassmorphism design and a calming "Midnight Mode" theme to soothe the eyes during late-night overthinking.
- **Secure Authentication**: User registration and login utilizing bcrypt password hashing and session management, backed by a robust PostgreSQL database.

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3 (Glassmorphism, CSS Variables, Animations), JavaScript (Fetch APIs, Web Speech API, Chart.js)
- **Backend**: Python 3, Flask, psycopg2
- **Database**: PostgreSQL (Hosted on Neon)
- **AI Integration**: Hugging Face Inference API (`huggingface_hub`) for text generation and emotion extraction.

## 🚀 Getting Started

Follow these instructions to get the platform running locally.

### Prerequisites

- Python 3.8+
- A PostgreSQL database (or Neon Database URL)
- A Hugging Face account and Access Token

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/harshith1432/AI-Boyfriend-Listener.git
   cd AI-Boyfriend-Listener
   ```

2. **Install dependencies**
   Install the required Python packages (it is recommended to use a virtual environment, but you can install globally):
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   Create a `.env` file in the root directory and add the following:
   ```env
   DATABASE_URL="your_postgresql_database_url_here"
   SECRET_KEY="super-secret-ventify-key"
   HF_TOKEN="your_hugging_face_access_token"
   ```

4. **Initialize the Database**
   Run the initialization script to create the necessary tables:
   ```bash
   python init_db.py
   ```

5. **Run the Application**
   Start the Flask development server:
   ```bash
   python app.py
   ```
   
   The app will be available at `http://127.0.0.1:5000/`.

## 📂 Project Structure

```
AI Boyfriend Listener/
│
├── static/                # Static assets
│   ├── css/style.css      # Core Glassmorphism design
│   └── js/                # (Inline JS in templates currently)
│
├── templates/             # Jinja2 HTML templates
│   ├── base.html          # Base layout
│   ├── index.html         # Landing page
│   ├── register.html      # User registration
│   ├── login.html         # User login
│   ├── chat.html          # Core Vent chat workspace
│   ├── dashboard.html     # Mood analytics
│   └── settings.html      # AI Personality and Voice settings
│
├── routes/                # Flask Blueprints for routing
│   ├── __init__.py
│   ├── auth.py            # Login, register, logout logic
│   ├── api.py             # Chat and history endpoints
│   └── dashboard.py       # Stats aggregation for Chart.js
│
├── services/              # External integrations
│   ├── __init__.py
│   └── ai_service.py      # HuggingFace logic and prompts
│
├── schema.sql             # SQL table definitions
├── init_db.py             # Script to initialize DB from schema
├── app.py                 # Main Flask application entrypoint
├── requirements.txt       # Python dependencies
└── .env                   # Ignored environment variables
```

## 🔒 Security Data Privacy

Ventify handles sensitive user emotions and thoughts. Ensure your `DATABASE_URL` and `HF_TOKEN` are kept secure and never committed to version control. Passwords are mathematically hashed using `bcrypt` before storage.

## ✨ Future Enhancements

- "Send to Real BF" functionality.
- Custom breathing exercise animations for Anger management.
- Integration with premium voice provider (e.g., ElevenLabs) for hyper-realistic TTS.
- Emotion Heatmaps.

---
*Created as the ultimate emotional listening companion.*
