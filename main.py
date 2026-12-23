import os

# 2 AM fridge excuse; punch lands on the final word.
ENTRY = "At 2 AM I flagged low cheese; you snoozed me, then stole the cheesecake."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
