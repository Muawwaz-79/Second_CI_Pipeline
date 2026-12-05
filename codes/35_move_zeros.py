"""Program 35: Move All Zeros to the End."""


def move_zeros(lst: list) -> list:
    """Return a new list with all zeros moved to the end,
    keeping the order of the other elements."""
    non_zeros = [x for x in lst if x != 0]
    zeros = [x for x in lst if x == 0]
    return non_zeros + zeros


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by space: ").split()))
    print(move_zeros(numbers))
