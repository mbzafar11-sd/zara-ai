from flask import Flask, request, jsonify
import requests, os

app = Flask(__name__)

TOKEN = os.environ.get("WHATSAPP_TOKEN")  # your latest token
PHONE_ID = "915331214802208"
VERIFY_TOKEN = "zara123"

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "wrong token", 403

@app.route("/webhook", methods=["POST"])
def receive():
    data = request.json
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        from_num = msg["from"]
        text = msg["text"]["body"]
        reply = f"Hi! I'm Zara 🤖 You said: {text}. How can I help you today?"
        requests.post(
            f"https://graph.facebook.com/v21.0/{PHONE_ID}/messages",
            headers={"Authorization": f"Bearer {TOKEN}"},
            json={"messaging_product":"whatsapp","to":from_num,"text":{"body":reply}}
        )
    except Exception as e:
        print(e)
    return jsonify({"status":"ok"})

@app.route("/")
def home():
    return "Zara is running!"
