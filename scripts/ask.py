import os
import subprocess

DATA_DIR = "data/raw"

query = input("Bạn hỏi: ").strip()

if not query:
    print("Bạn chưa nhập câu hỏi.")
    exit()

matches = []

for filename in os.listdir(DATA_DIR):
    path = os.path.join(DATA_DIR, filename)

    if not os.path.isfile(path):
        continue

    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()

        if any(word.lower() in text.lower() for word in query.split()):
            matches.append((filename, text))

    except Exception:
        pass

context = ""

for filename, text in matches:
    context += f"\n--- {filename} ---\n{text}\n"

if not context:
    context = "Không tìm thấy tài liệu liên quan."

prompt = f"""Bạn là SAIMON, một AI local.
Hãy trả lời câu hỏi dựa trên dữ liệu được tìm thấy bên dưới.
Nếu dữ liệu không có câu trả lời, hãy nói rõ là không tìm thấy.

DỮ LIỆU:
{context}

CÂU HỎI:
{query}

TRẢ LỜI:
"""

MODEL = "/home/ben10/.cache/huggingface/hub/models--bartowski--Qwen_Qwen3.5-4B-GGUF/snapshots/4168f45a16a1290d65a4ec0fa312ae917a4c15d6/Qwen_Qwen3.5-4B-Q4_K_M.gguf"

subprocess.run([
    "/home/ben10/llama.cpp/build/bin/llama-cli",
    "-m", MODEL,
    "-t", "4",
    "-n", "128",
    "-p", prompt
])
