import os

LINE = "I need it — I swear it's tiny: three lines of code, plus 214 transitive dependencies to give them an entourage."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
