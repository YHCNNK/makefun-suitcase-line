"""One Line From Your Suitcase After the Trip entry."""

ENTRY = (
    "I left as carry-on and came home as checked baggage: one broken wheel, "
    "sand in every zip, and a sock that isn't yours."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
