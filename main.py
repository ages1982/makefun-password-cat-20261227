"""Write the entry text: one line, at most 140 characters.

One-line excuse for forgetting a password again: the cat walked across the keyboard, so it is whatever she typed during her 3 a.m. solo.
"""
import os

TEXT = "I changed it after my cat walked across the keyboard, so now it's whatever she typed during her 3 a.m. solo."
assert 1 <= len(TEXT) <= 140

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
