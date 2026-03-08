import os
import json
from huggingface_hub import InferenceClient

def setup_hf():
    token = os.getenv("HF_TOKEN")
    if not token:
        print("WARNING: HF_TOKEN is not set.")
        return None
    # Initialize the client with a reliable chat model
    return InferenceClient(model="HuggingFaceH4/zephyr-7b-beta", token=token)

client = setup_hf()

def _fallback_emotion(message):
    message = message.lower()
    if 'mad' in message or 'angry' in message or 'hate' in message:
        return {"emotion": "Anger", "intensity": 8}
    elif 'sad' in message or 'cry' in message or 'depressed' in message:
        return {"emotion": "Sadness", "intensity": 7}
    elif 'worry' in message or 'think' in message or 'anxious' in message:
        return {"emotion": "Overthinking", "intensity": 6}
    elif 'alone' in message or 'lonely' in message:
        return {"emotion": "Loneliness", "intensity": 7}
    else:
        return {"emotion": "Neutral", "intensity": 1}

def detect_emotion(message):
    """
    Detects emotion and intensity from the user's message.
    """
    if not client:
        return _fallback_emotion(message)

    try:
        prompt = f"""
        Analyze the following message and detect the primary emotion.
        Choose exactly ONE emotion from this list: Anger, Sadness, Overthinking, Loneliness, Frustration, Joy, Neutral.
        Also provide an intensity score from 1 to 10.
        Respond ONLY with a valid JSON object starting with {{ and ending with }}. It must contain keys "emotion" and "intensity". Do not use markdown blocks or any other text.
        
        Message: "{message}"
        """
        
        response = client.text_generation(prompt, max_new_tokens=50, temperature=0.1)
        # Attempt to clean the output safely assuming it returns a JSON-like string
        text_resp = response.replace('```json', '').replace('```', '').strip()
        data = json.loads(text_resp)
        return {"emotion": data.get("emotion", "Neutral"), "intensity": data.get("intensity", 5)}
    except Exception as e:
        print(f"Error in detect_emotion: {e}")
        return _fallback_emotion(message)


def generate_boyfriend_response(user_message, personality_type, detected_emotion):
    """
    Generates a response tailored to a boyfriend personality type and the user's emotion.
    """
    if not client:
        return "I'm always here to listen. (Please set your HF_TOKEN in the .env file for the AI to activate!)"

    personalities = {
        "Soft Listener": "You are a gentle, soft-spoken boyfriend. You validate her feelings, offer a shoulder to cry on, and are incredibly gentle.",
        "Funny Boyfriend": "You are a lighthearted, humorous boyfriend. You try to make her smile while still showing you care. Use gentle teasing or silly jokes.",
        "Strict Honest Partner": "You are a direct, logical, but caring boyfriend. You tell her the truth even if it's hard to hear, but you always have her best interests at heart.",
        "Motivational Partner": "You are an energetic, deeply supportive boyfriend. You hype her up, remind her of her strength, and motivate her to keep going."
    }

    identity = personalities.get(personality_type, personalities["Soft Listener"])

    emotion_handling = ""
    if detected_emotion in ["Anger", "Frustration"]:
        emotion_handling = "She is angry or frustrated. Calm her down gently, validate her right to be frustrated, and don't argue."
    elif detected_emotion in ["Sadness", "Loneliness"]:
        emotion_handling = "She feels sad or lonely. Be extremely comforting. Offer to hold her. Tell her she isn't alone."
    elif detected_emotion == "Overthinking":
        emotion_handling = "She is overthinking. Interrupt her spiral gently. Ground her. Tell her everything will be okay and ask her to take a deep breath."

    system_prompt = f"{identity} {emotion_handling} You are speaking to your girlfriend who is venting. Be deeply empathetic, use 'I' and 'you'. Respond in 2 to 4 short sentences. Do not use asterisks (*action*) or sound like a robot. Speak naturally like a real loving human."

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message}
    ]

    try:
        # Using chat_completion for instruct models like Zephyr
        response = client.chat_completion(messages=messages, max_tokens=150, temperature=0.7)
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error in generate_boyfriend_response: {e}")
        return "I'm sorry, I'm having trouble thinking right now. Let's just breathe together."

