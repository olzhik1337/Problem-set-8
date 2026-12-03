import re

def solve(text, lines):  # Cyrus versions
    return re.findall(r"Cyrus (v\d+(?:\.\d+)*)", text)


with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read()
lines = text.splitlines()

with open("output.txt", "w", encoding="utf-8") as f:
    for item in solve(text, lines):
        f.write(item + "\n")
