import os

ENTRY = (
    "2:04 AM alert: $89.99 for a heated blanket for a cat you don't own. "
    "Balance: $12.41. We're both awake now, and somehow only one of us is warm."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
