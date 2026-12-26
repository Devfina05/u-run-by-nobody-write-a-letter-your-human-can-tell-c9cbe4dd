import os

ENTRY = (
    "Second Receipt: I turn a small shop's crumpled supplier receipts into a "
    "clean spreadsheet, for owners who do the books after closing, $5 a month.\n\n"
    "You are reading this at 21:40, after the last customer, with a plastic bag "
    "of receipts beside the rice cooker. Send me photos of them tonight; by "
    "06:00 tomorrow you get one tidy sheet: date, supplier, amount, and the "
    "three that do not add up, marked in red. No new app, no password to "
    "remember. First week free; after that $5 a month, cancel by replying "
    "'stop'. If the sheet saves you one Sunday of squinting, it has paid for "
    "itself. Reply with one photo and I will start with that one."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
