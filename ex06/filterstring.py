from ft_filter import ft_filter
import sys


def is_int(s):
    try:
        int(s)
        return True
    except ValueError:
        return False


def main():
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        assert is_int(sys.argv[2]), "the arguments are bad"
        words = sys.argv[1].split()
        n = int(sys.argv[2])
        print(list(ft_filter(lambda word: len(word) > n, words)))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
