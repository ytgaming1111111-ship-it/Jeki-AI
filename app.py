
import os
from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)

api_key = os.environ.get("OPENAI_API_KEY")

client = OpenAI(api_key=api_key) if api_key else None

@app.route("/")
def home():
    return "JEKI AI Backend is running!"

@app.route("/health")
def health():
    return jsonify({"status": "online"})

@app.route("/chat", methods=["POST"])
def chat():
    if client is None:
        return jsonify({"error": "AI key not configured"}), 503

    data = request.get_json(silent=True) or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Message is required"}), 400

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            instructions="You are Jeki, a helpful personal AI assistant. Reply in Bengali when the user speaks Bengali.",
            input=message
        )

        return jsonify({
            "reply": response.output_text
        })

    except Exception:
        app.logger.exception("AI request failed")
        return jsonify({
            "error": "AI service temporarily unavailable"
        }), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
