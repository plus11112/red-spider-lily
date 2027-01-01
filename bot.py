import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Red Spider is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    update = request.json or {}
    message = update.get("message", {})
    text = message.get("text", "")
    chat_id = message.get("chat", {}).get("id")

    if chat_id and text == "/gift":
        keyboard = {
            "inline_keyboard": [[
                {
                    "text": "🌺 ОТКРЫТЬ ПОДАРОК",
                    "url": "https://plus11112.github.io/red-spider-lily/"
                }
            ]]
        }

        requests.post(URL + "/sendMessage", json={
            "chat_id": chat_id,
            "text": "🌹 Для тебя есть подарок!\n\nОткрой его ❤️",
            "reply_markup": keyboard
        })

    return {"ok": True}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
