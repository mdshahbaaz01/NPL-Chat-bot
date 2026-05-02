from flask import Flask, request, jsonify, render_template
from thefuzz import process, fuzz
import os
from datetime import datetime

app = Flask(__name__)

# --- Enhanced Rule-Based Logic (Fuzzy Matching) ---
RESPONSES = {
    "hello, hi, greetings, hey": "Hello there! How can I help you today?",
    "how are you doing": "I'm just a bunch of code, but I'm functioning perfectly!",
    "pricing cost price how much, pricing, What is the pricing?": "Our basic plan starts at $15/month. Would you like a link to our pricing page?",
    "support help broken issue problem": "I can help with that. Please describe the problem you are facing.",
    "talk to human agent person": "Transferring you to a human agent... (Just kidding, I'm all you've got right now!)",
    "bye goodbye see ya": "Goodbye! Have a great day!", "Tell me the name of our HOD sir, HOD sir": "Dr. Shernabasappa Shetkar", 
    "Project team": "**Team Members Names:**\nMohammed Faizan Ali\nMohammad Shahbaaz\nMohsin Malik\nMohd Inzemam Ahemd\nMd Saheil Pasha"
}

# Extract keys to use as our "intents"
INTENT_KEYS = list(RESPONSES.keys())

def log_unmatched_query(user_input):
    """Logs queries the bot didn't understand to a text file."""
    if not os.path.exists('logs'):
        os.makedirs('logs')
    with open('logs/unmatched.txt', 'a', encoding='utf-8') as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {user_input}\n")

def get_bot_response(user_input):
    # Using token_set_ratio to match overlapping words instead of entire sentence length
    best_match, score = process.extractOne(user_input.lower(), INTENT_KEYS, scorer=fuzz.token_set_ratio)
    
    # Confidence threshold set to 65%
    if score >= 65:
        return RESPONSES[best_match]
    else:
        log_unmatched_query(user_input)
        return "I'm sorry, I don't quite understand that. Could you try rephrasing, or use one of the quick options below?"

# --- Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    
    bot_reply = get_bot_response(user_message)
    return jsonify({"response": bot_reply})

if __name__ == '__main__':
    app.run(debug=True)