import os

os.makedirs("/output", exist_ok=True)

line = "I rang at 7:00, got launched into the laundry like a rugby ball, and decided a $6 plastic clock does not get paid enough to die for your 8:00 meeting."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
