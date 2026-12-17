"""Explain Your Job to Grandma in One Line entry.

Cloud work as rented warehouse shelves, with a 3:07 a.m. breakage call.
"""

ENTRY = "Grandma, I'm a cloud engineer—I rent shelves inside strangers' enormous computer warehouses, and whenever one breaks at 3:07 a.m., they telephone me, never the landlord."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
