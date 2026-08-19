import os

DATA_DIR = os.path.expanduser("~/marine_ai/data/raw")

query = input("Tìm kiếm: ").strip().lower()

if not query:
    print("Chưa nhập từ khóa.")
    exit()

found = False

for filename in os.listdir(DATA_DIR):
    path = os.path.join(DATA_DIR, filename)

    if not os.path.isfile(path):
        continue

    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    if query in text.lower():
        print(f"\n=== {filename} ===")
        print(text)
        found = True

if not found:
    print("Không tìm thấy tài liệu.")
