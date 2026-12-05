"""Program 33: Find the First Non-Repeating Character."""


def first_non_repeating(s: str):
    """Return the first character that appears only once, else None."""
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None


if __name__ == "__main__":
    text = input("Enter a string: ")
    result = first_non_repeating(text)
    if result is None:
        print("No non-repeating character found.")
    else:
        print(f"First non-repeating character: {result}")
