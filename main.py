import os

LINE = (
    "The bug report says 'user error,' and the user is "
    "me, past me, who left a comment saying 'temporary fix, do not touch' in 2023."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
