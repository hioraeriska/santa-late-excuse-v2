import os

ENTRY = "Sorry I'm late — Mrs. Claus audited the sleigh at midnight: 3,000 gifts were addressed to one boy named 'Me'."


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
