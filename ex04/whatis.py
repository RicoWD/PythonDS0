import sys


def whatis() -> int:
    if len(sys.argv) == 1:
        return

    try:
        assert len(sys.argv) <= 2, "more than one argument is provided"
    except AssertionError as e:
        print("AssertionError:", e)
        return 1

    try:
        nb = int(sys.argv[1])
    except ValueError:
        print("AssertionError: argument is not an integer")
        return 1

    if nb % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")


whatis()
