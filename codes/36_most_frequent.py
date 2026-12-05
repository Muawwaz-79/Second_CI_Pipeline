"""Program 36: Find the Most Frequent Element in a List."""


def most_frequent(lst: list):
    """Return the element that appears most often in the list.
    Returns None for an empty list."""
    if not lst:
        return None
    counts = {}
    for item in lst:
        counts[item] = counts.get(item, 0) + 1
    return max(counts, key=counts.get)


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by space: ").split()))
    print(f"Most frequent element: {most_frequent(numbers)}")
