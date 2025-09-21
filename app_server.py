from flask import Flask, request, jsonify
import subprocess, json, os, time

app = Flask(__name__)

@app.route("/ping")
def ping():
    return "ok", 200

@app.route("/ask", methods=["POST"])
def ask():
    p = request.json.get("prompt","")
    r = subprocess.run([os.path.expanduser("~/arshan_run/main"), "-p", p], capture_output=True, text=True)
    return jsonify({"text": r.stdout.strip()})

@app.route("/speak", methods=["POST"])
def speak():
    data = request.json
    text = data.get("text","")
    subprocess.run(["tts","--text",text,"--out_path",os.path.expanduser("~/storage/shared/arshan_tts.wav")])
    return jsonify({"status":"ok"})

@app.route("/learn", methods=["POST"])
def learn():
    os.makedirs(os.path.expanduser("~/arshan_kb"), exist_ok=True)
    with open(os.path.expanduser("~/arshan_kb/memory.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": time.time(), "prompt": request.json.get("prompt"), "response": request.json.get("response")})+"\n")
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
