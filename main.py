"""Write one funny line pitching a terrible pizza topping.

The line pitches a pizza topped with soggy cornflakes: a vivid image
(the flakes go limp in the steam) with a surprising turn at the end
(they betray the eater mid-bite and drag the cheese down with them).
"""

LINE = (
    "Try our pizza topped with soggy cornflakes: they go limp in the steam, "
    "then betray you mid-bite and drag the cheese down with them."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
