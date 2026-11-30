"""Write the one-line meeting excuse to /output/entry.txt."""
import os

LINE = "Sorry I missed it, my cat learned to dial 911, so I spent the morning explaining to an officer that my toaster is fine."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
