"""Program 37: Rotate a String by K Positions."""


def rotate_string(s: str, k: int) -> str:
    """Rotate string s to the right by k positions.
    Example: rotate_string("abcdef", 2) -> "efabcd".
    """
    if not s:
        return s
    k = k % len(s)
    return s[-k:] + s[:-k] if k else s


if __name__ == "__main__":
    text = input("Enter a string: ")
    k = int(input("Enter k: "))
    print(rotate_string(text, k))
