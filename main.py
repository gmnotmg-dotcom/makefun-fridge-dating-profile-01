import os

LINE = (
    "About him: single, buys kale with good intentions, lets it die "
    "beside three mustards and a mystery container from March, "
    "then opens me at 2 a.m. "
    "expecting dinner and emotional support. - His fridge"
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
