RATING = "1 star"
BEATS = (
    "subscription requires rent",
    "knees predict rain",
    "a 4-year-old just fired me for cutting her toast diagonally "
    "instead of squares",
)


def render():
    return RATING + ": " + BEATS[0] + ", " + BEATS[1] + ", and " + BEATS[2] + "."


ENTRY = render()


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
