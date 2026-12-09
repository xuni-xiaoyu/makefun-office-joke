import os

LINE = (
    "Our office replaced meetings with a shared doc, so now twelve "
    "people silently watch one cursor blink for a full hour."
)


def main():
    assert 1 <= len(LINE) < 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
