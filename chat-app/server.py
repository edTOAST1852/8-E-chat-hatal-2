from flask import Flask, request, jsonify, send_from_directory
import json, os, time

app = Flask(__name__, static_folder="static")
DATA_FILE = "data.json"

def load_messages():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_messages(msgs):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(msgs, f, ensure_ascii=False, indent=2)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/messages", methods=["GET", "POST"])
def messages():
    msgs = load_messages()
    if request.method == "POST":
        data = request.json or {}
        msg = {
            "from": data.get("from", "Anonim"),
            "text": data.get("text", ""),
            "ts": time.time()
        }
        msgs.append(msg)
        save_messages(msgs)
        return jsonify({"ok": True})
    return jsonify(msgs)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
