"""Emit the session-expired one-liner to the entry output file."""

import os

LINE = (
    "Your session expired for your security, taking your unsaved "
    "47-field form, the last two tickets in your cart, and your "
    "place in line. Log in again; the abandoned-cart emails never "
    "logged out."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    written = False
    for directory in ("/output", "./output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(
                os.path.join(directory, "entry.txt"), "w", encoding="utf-8"
            ) as handle:
                handle.write(LINE)
            written = True
            break
        except OSError:
            continue
    if not written:
        raise OSError("could not write entry.txt to /output or ./output")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
