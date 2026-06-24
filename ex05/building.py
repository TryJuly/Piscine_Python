
import sys


def main() -> int:
    """Count characters in a string by category."""
    if len(sys.argv) > 2:
        print("AssertionError.")
        return (1)

    elif len(sys.argv) == 1:
        print("What is the text to count ?")
        string = sys.stdin.read()
    else:
        string = sys.argv[1]
    upper = sum(1 for c in string if c.isupper())
    lower = sum(1 for c in string if c.islower())
    digit = sum(1 for c in string if c.isdigit())
    punct = sum(1 for c in string if c.isprintable()
                and not c.isalnum() and not c.isspace())
    print("The text contains ", len(string), " characters:")
    print(upper, " upper letters")
    print(lower, " lower letters")
    print(punct, " punctuation marks")
    print(string.count(' ') + string.count('\r'), "spaces")
    print(digit, " digits")
    return (0)


if __name__ == "__main__":
    print(main.__doc__)
    main()
