import os

LINE = "My toddler hid my laptop charger in the toilet, then sat on the lid like a tiny bouncer who only accepted fruit snacks."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
