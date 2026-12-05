from pathlib import Path

path = Path("shopping.txt")

if not path.exists():
    print("File doesn't exist")

else:
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            print(line.strip(), end="")


all_text = path.read_text()

print(all_text)
