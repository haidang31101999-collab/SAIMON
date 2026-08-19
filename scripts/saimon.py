import os
import requests
import re

DATA_DIR = os.path.expanduser("~/marine_ai/data/raw")
API_URL = "http://127.0.0.1:8080/v1/chat/completions"

MAX_DOCUMENTS = 3
MAX_TOKENS = 128


def tokenize(text):
    return set(re.findall(r"[a-zA-ZÀ-ỹ0-9]+", text.lower()))


def search(query):
    query_words = tokenize(query)

    if not query_words:
        return []

    results = []

    if not os.path.exists(DATA_DIR):
        return []

    for filename in os.listdir(DATA_DIR):
        path = os.path.join(DATA_DIR, filename)

        if not os.path.isfile(path):
            continue

        if not filename.lower().endswith(".txt"):
            continue

        try:
            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

            text_words = tokenize(text)

            score = len(query_words & text_words)

            if score > 0:
                results.append((score, filename, text))

        except Exception as e:
            print(f"Lỗi đọc {filename}: {e}")

    results.sort(key=lambda x: x[0], reverse=True)

    return results[:MAX_DOCUMENTS]


def ask_qwen(prompt):
    try:
        response = requests.post(
            API_URL,
            json={
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "max_tokens": MAX_TOKENS
            },
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        message = data["choices"][0]["message"]

        answer = message.get("content", "").strip()

        return answer

    except Exception as e:
        return f"Lỗi kết nối Qwen: {e}"


def main():
    print("================================")
    print("        SAIMON LOCAL AI")
    print("================================")
    print("Kho dữ liệu:", DATA_DIR)
    print("Qwen server:", API_URL)
    print("Gõ 'exit' để thoát.")
    print()

    while True:
        try:
            question = input("SAIMON > ").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nSAIMON đã tắt.")
            break

        if not question:
            continue

        if question.lower() in ["exit", "quit", "thoat"]:
            print("SAIMON đã tắt.")
            break

        results = search(question)

        if not results:
            print(
                "\nSAIMON: Tôi không tìm thấy thông tin "
                "liên quan trong kho dữ liệu local."
            )
            continue

        context = ""

        for score, filename, text in results:
            context += (
                f"\n--- TÀI LIỆU: {filename} "
                f"(độ liên quan: {score}) ---\n"
            )
            context += text
            context += "\n"

        prompt = f"""Bạn là SAIMON, một AI local.

Hãy trả lời câu hỏi CHỈ dựa trên tài liệu được cung cấp bên dưới.

Nếu tài liệu không đủ thông tin để trả lời, hãy nói:
"Thông tin trong kho chưa đủ để trả lời câu này."

Không được tự bịa thông tin.
Không được nói bạn là GPT-3.5 hoặc một AI khác.
Trả lời bằng tiếng Việt, ngắn gọn và rõ ràng.

TÀI LIỆU:
{context}

CÂU HỎI:
{question}

TRẢ LỜI:
"""

        answer = ask_qwen(prompt)

        if answer:
            print("\nSAIMON:", answer)
        else:
            print(
                "\nSAIMON: Qwen không trả về câu trả lời."
            )


if __name__ == "__main__":
    main()
