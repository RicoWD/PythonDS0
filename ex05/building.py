import sys


def main() -> None:
    """Count and display the different character types in a string."""
    try:
        assert len(sys.argv) <= 2, "one argument is expected"
    except AssertionError as e:
        print("AssertionError:", e)
        return 1

    if len(sys.argv) == 1:
        print("What is the text to count?")
        content = sys.stdin.readline()
    else:
        content = sys.argv[1]

    total = len(content)
    uppers = 0
    lowers = 0
    puncs = 0
    spaces = 0
    digits = 0

    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~§«»…—–‘’“”¿¡"

    for char in content:
        if char.isupper():
            uppers += 1
        elif char.islower():
            lowers += 1
        elif char in punctuation:
            puncs += 1
        elif char.isspace():
            spaces += 1
        elif char.isdigit():
            digits += 1

    print(f"The text contains {total} characters:")
    print(f"{uppers} upper letters")
    print(f"{lowers} lower letters")
    print(f"{puncs} punctuation marks")
    print(f"{spaces} spaces")
    print(f"{digits} digits")


if __name__ == "__main__":
    main()
