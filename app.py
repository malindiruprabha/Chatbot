import requests
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

API_KEY = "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"

def call_chat_api(user_message):
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:5000",  # Required by OpenRouter
        "X-Title": "My Chatbot App"
    }

    data = {
        "model": "mistralai/mistral-7b-instruct",
        "messages": [
            {"role": "user", "content": user_message}
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        try:
            json_data = response.json()
            if 'choices' in json_data and len(json_data['choices']) > 0:
                return json_data['choices'][0]['message']['content']
            else:
                return "Error: Empty response from model."
        except Exception as e:
            return f"Error parsing response: {str(e)}"
    else:
        return f"Error {response.status_code}: {response.text}"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    bot_reply = call_chat_api(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
