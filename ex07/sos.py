import sys


def main():
    """morse code encoder"""
    try:
        assert len(sys.argv) == 2, "the arguments are bad"
        assert sys.argv[1].replace(" ", "").isalnum(), "the arguments are bad"
        assert sys.argv[1].replace(" ", "").isascii(), "the arguments are bad"
        inp = sys.argv[1].upper()
        MORSE_CODE_DICT = {
            'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
            'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
            'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
            'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
            'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
            'Z': '--..',
            '0': '-----', '1': '.----', '2': '..---', '3': '...--',
            '4': '....-', '5': '.....', '6': '-....', '7': '--...',
            '8': '---..', '9': '----.', ' ': '/'
        }
        res = [MORSE_CODE_DICT.get(char) for char in inp]
        res_str = " ".join(res)
        print(res_str)
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
