import os

ENTRY = "Sorry I'm late — I put my shoes on the wrong feet, penguin-walked to the door, and had to renegotiate with both of them."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
