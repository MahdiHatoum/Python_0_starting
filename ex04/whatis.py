import sys


def is_int(s):
    """checks if s can be cast to int"""
    try:
        int(s)
        return True
    except ValueError:
        return False


def main():
    """checks whether the first argument is Even or Odd"""
    try:
        if len(sys.argv) == 1:
            sys.exit(0)

        assert len(sys.argv) == 2, "more than one argument is provided"
        assert is_int(sys.argv[1]), "argument is not an integer"
        print(f"I'm {['Even', 'Odd'][int(sys.argv[1]) % 2]}.")
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
