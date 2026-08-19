import os

RAW_DIR = os.path.expanduser("~/marine_ai/data/raw")
CHUNK_DIR = os.path.expanduser("~/marine_ai/data/chunks")

CHUNK_SIZE = 800
OVERLAP = 100


def chunk_text(text):
    text = text.strip()

    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += CHUNK_SIZE - OVERLAP

    return chunks


def main():
    os.makedirs(CHUNK_DIR, exist_ok=True)

    for filename in os.listdir(RAW_DIR):

        if not filename.lower().endswith(".txt"):
            continue

        raw_path = os.path.join(RAW_DIR, filename)

        with open(raw_path, "r", encoding="utf-8") as f:
            text = f.read()

        chunks = chunk_text(text)

        base_name = os.path.splitext(filename)[0]

        for i, chunk in enumerate(chunks, 1):
            output_name = f"{base_name}_{i:03d}.txt"
            output_path = os.path.join(CHUNK_DIR, output_name)

            with open(output_path, "w", encoding="utf-8") as f:
                f.write(chunk)

        print(f"{filename}: {len(chunks)} chunks")


if __name__ == "__main__":
    main()
