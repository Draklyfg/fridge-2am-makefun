import os

# Late-night fridge alibi, with the gag saved for the last word.
ENTRY = "At 2 AM I warned cheese was low; you snoozed me, then swiped the cheesecake."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
