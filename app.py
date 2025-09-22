from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# Simpan API Key di environment variable biar lebih aman
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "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")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "deepseek/deepseek-chat-v3.1:free"

@app.route("/fitness-trainer", methods=["POST"])
def fitness_trainer():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        if not user_message:
            return jsonify({"error": "Message is required"}), 400

        # Payload ke OpenRouter
        payload = {
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a professional AI Fitness Trainer. Give personalized workout, nutrition, and motivation advice."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        }

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENROUTER_API_KEY}"
        }

        response = requests.post(OPENROUTER_URL, headers=headers, json=payload)

        if response.status_code != 200:
            return jsonify({"error": "Failed to connect OpenRouter", "details": response.text}), 500

        result = response.json()
        reply = result["choices"][0]["message"]["content"]

        return jsonify({
            "user_message": user_message,
            "ai_reply": reply
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/", methods=["GET"])
def index():
    return jsonify({"message": "AI Fitness Trainer API is running"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
