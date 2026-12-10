import os

def build_entry():
    """Assemble the houseplant's updated will from its two bequests."""
    bequests = [
        "the good pot goes to the neighbour",
        "the empty watering can goes to you",
    ]
    return (
        "My will is updated: "
        + ", ".join(bequests)
        + " — they already water me on Tuesdays."
    )


ENTRY = build_entry()


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
