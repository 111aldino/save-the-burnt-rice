import os

ENTRY = (
    "1. Off the heat now. Vent smoky steam, lid tilted away; do not stir.\n"
    "2. Spoon only the pale top layer into a bowl, leaving a buffer above the char.\n"
    "3. Cover with a damp towel for 5 minutes to absorb odor, then fluff gently apart."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.count("\n") == 2
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
