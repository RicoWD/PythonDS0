import sys


def main() -> None:
    """Filter word in a list greater than a given integer"""
    try:
        assert len(sys.argv) == 3 and sys.argv[1].isascii() and sys.argv[2].isdigit(), "the arguments are bad"
    except AssertionError as e:
        print("AssertionError:", e)
        return 1

    count_word = 0

    for char in sys.argv[1]:
        if char.isspace():
            count_word += 1

    print(count_word)



if __name__ == "__main__":
    main()
