import sys


def checkInput(string) -> bool:

    for char in string:
        if not (char.isalnum() or char.isspace()):
            return False
    return True


def main():
    MORSE = {
        " ": "/",
        "A": ".-",
        "B": "-...",
        "C": "-.-.",
        "D": "-..",
        "E": ".",
        "F": "..-.",
        "G": "--.",
        "H": "....",
        "I": "..",
        "J": ".---",
        "K": "-.-",
        "L": ".-..",
        "M": "--",
        "N": "-.",
        "O": "---",
        "P": ".--.",
        "Q": "--.-",
        "R": ".-.",
        "S": "...",
        "T": "-",
        "U": "..-",
        "V": "...-",
        "W": ".--",
        "X": "-..-",
        "Y": "-.--",
        "Z": "--..",
        "0": "-----",
        "1": ".----",
        "2": "..---",
        "3": "...--",
        "4": "....-",
        "5": ".....",
        "6": "-....",
        "7": "--...",
        "8": "---..",
        "9": "----.",
    }

    try:
        assert len(sys.argv) == 2 and \
            checkInput(sys.argv[1]), "the arguments are bad"
    except AssertionError as e:
        print(f"AssertionError: {e}")
        return

    string = sys.argv[1].upper()
    res = ""
    for char in string:
        if MORSE[char]:
            res += MORSE[char]
            res += " "
    print(res[:-1])


if __name__ == "__main__":
    main()
