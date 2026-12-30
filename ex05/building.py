import sys


def char_counter(text: str) -> list[int]:
    """counts each type of character in {text} and returns them as a list"""
    counts = [0, 0, 0, 0, 0]
    punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    for char in text:
        if char.isupper():
            counts[0] += 1
        elif char.islower():
            counts[1] += 1
        elif char in punctuation:
            counts[2] += 1
        elif char.isspace():
            counts[3] += 1
        elif char.isdigit():
            counts[4] += 1
    return counts


def main():
    """handles incorrect input, calls char_counter, and prints the output"""
    try:
        assert len(sys.argv) <= 2, "more than one argument is provided"

        if len(sys.argv) < 2:
            print("What is the text to count?\n", end="", flush=True)
            text = sys.stdin.readline()
        elif len(sys.argv[1]) == 0:
            print("What is the text to count?\n", end="", flush=True)
            text = sys.stdin.readline()
        else:
            text = sys.argv[1]

        counts = char_counter(text)

        print(f"The text contains {len(text)} characters:")
        print(f"{counts[0]} upper letters")
        print(f"{counts[1]} lower letters")
        print(f"{counts[2]} punctuation marks")
        print(f"{counts[3]} spaces")
        print(f"{counts[4]} digits")

    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
