"""Write the empty mug refill text entry to /output/entry.txt."""

import os

ENTRY = (
    "3:04 PM. I'm empty, you're rereading the same email, and the "
    "kettle's judging us both. Refill me - I'll keep you awake, "
    "you keep me employed."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"{len(text)} chars -> {path}: {text}")


if __name__ == "__main__":
    main()
