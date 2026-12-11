import os

LINE = "Four billion years pulling your tides and watching lights blink on, and the best you've done is a telescope to stare back at me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
print(f"Wrote {len(LINE)} characters to /output/entry.txt")
