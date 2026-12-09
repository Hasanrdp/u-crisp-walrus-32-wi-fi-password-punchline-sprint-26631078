"""Wi-Fi Password Punchline entry: emit the one-line joke."""
import os

ENTRY = "My Wi-Fi password is my ex's birthday — I type it every day and the router still won't commit."
OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in os.listdir(OUT_DIR):
        path = os.path.join(OUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt")


if __name__ == "__main__":
    main()
