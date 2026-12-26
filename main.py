import os

ENTRY = "★★ 2026 review: a man opens 47 browser tabs, forgets why he opened any, and calls the pile a workflow; the twist is the sequel already has a trailer and it is only Tuesday."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
    print(len(ENTRY))
