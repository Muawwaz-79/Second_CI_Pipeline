"""Program 31: Check Pangram String.

A pangram is a sentence that contains every letter of the
English alphabet (a-z) at least once, e.g.
"The quick brown fox jumps over the lazy dog".
"""


def is_pangram(sentence: str) -> bool:
    """Return True if sentence is a pangram, else False."""
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    letters = set(sentence.lower())
    return alphabet <= letters


if __name__ == "__main__":
    test_sentence = input("Enter a sentence: ")
    if is_pangram(test_sentence):
        print("It is a pangram.")
    else:
        print("It is not a pangram.")
