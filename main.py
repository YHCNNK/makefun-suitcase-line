"""Suitcase line, checked baggage."""
import pathlib

ENTRY = "I left as carry-on and came home as checked baggage: one broken wheel, sand in every zip, and a sock that isn't yours."


def run():
    try:
        folder = pathlib.Path("/output")
        folder.mkdir(parents=True, exist_ok=True)
        folder.joinpath("entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
    print(ENTRY)


run()
