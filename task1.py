import re

def find_in_lines(lines, pattern, flags=0):
    """Return group(1) of every line that matches pattern."""
    regex = re.compile(pattern, flags)
    result = []
    for line in lines:
        match = regex.search(line)
        if match:
            result.append(match.group(1))
    return result


def solve(text, lines):  # account names of senders
    return find_in_lines(lines, r"^From:\s*<?([^@\s<]+)@")


with open("mailbox.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read()
lines = text.splitlines()

with open("output.txt", "w", encoding="utf-8") as f:
    for item in solve(text, lines):
        f.write(item + "\n")
