import sys


def is_int(s):
    try:
        int(s)
        return True
    except ValueError:
        return False


if len(sys.argv) == 1:
    sys.exit(0)

assert len(sys.argv) == 2, "more than one argument is provided"
assert is_int(sys.argv[1]), "argument is not an integer"

print(f"I'm {['Even', 'Odd'][int(sys.argv[1]) % 2]}.")
