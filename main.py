"""One Line, One Excuse — writes a single-sentence funny excuse to entry.txt."""
import os

ENTRY = "We delayed the game again because the final boss keeps beating our own developers, and HR won't let us ship until one of us actually beats him."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
