"""Program 32: Count Words in a Sentence."""


def count_words(sentence: str) -> int:
    """Return the number of words in a sentence.

    Words are separated by whitespace. Empty / blank
    sentences have 0 words.
    """
    if not sentence or not sentence.strip():
        return 0
    return len(sentence.split())


if __name__ == "__main__":
    text = input("Enter a sentence: ")
    print(f"Number of words: {count_words(text)}")
