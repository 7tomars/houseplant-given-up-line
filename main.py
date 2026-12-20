import os

LINE = (
    "Don't bother watering me now. I dropped a leaf every week "
    "for months, you swept them up, and bought a new fern."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
