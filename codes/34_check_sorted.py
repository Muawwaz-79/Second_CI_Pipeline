"""Program 34: Check Whether a List Is Sorted."""


def is_sorted(lst: list) -> bool:
    """Return True if the list is sorted in ascending order."""
    return all(lst[i] <= lst[i + 1] for i in range(len(lst) - 1))


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by space: ").split()))
    if is_sorted(numbers):
        print("The list is sorted.")
    else:
        print("The list is not sorted.")
