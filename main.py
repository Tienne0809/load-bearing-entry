import os

LINE = (
    "It was a temporary fallback for one flaky call; now alerts expect "
    "its errors, retries keep its timing, and deleting it isn't cleanup "
    "— it's the real path's first deploy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
