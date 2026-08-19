from flask import Flask, render_template, request, jsonify
import subprocess

app = Flask(__name__)

MODEL = "/home/ben10/.cache/huggingface/hub/models--bartowski--Qwen_Qwen3.5-4B-GGUF/snapshots/4168f45a16a1290d65a4ec0fa312ae917a4c15d6/Qwen_Qwen3.5-4B-Q4_K_M.gguf"
LLAMA = "/home/ben10/llama.cpp/build/bin/llama-cli"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    if not message:
        return jsonify({"reply": "Bạn chưa nhập câu hỏi."})

    result = subprocess.run(
        [
            LLAMA,
            "-m", MODEL,
            "-t", "4",
            "-n", "128",
            "-p", message
        ],
        capture_output=True,
        text=True
    )

    return jsonify({"reply": result.stdout})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
