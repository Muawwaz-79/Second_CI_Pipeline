"""Program 38: Find the Missing Number Using XOR.

The list contains numbers from 1 to n with one number missing.
Example: [1, 2, 4, 5] -> missing number is 3.
"""


def missing_number_xor(nums: list) -> int:
    """Return the missing number using XOR."""
    n = len(nums) + 1
    xor_all = 0
    for i in range(1, n + 1):
        xor_all ^= i
    xor_nums = 0
    for num in nums:
        xor_nums ^= num
    return xor_all ^ xor_nums


if __name__ == "__main__":
    numbers = list(map(int, input("Enter numbers separated by space: ").split()))
    print(f"Missing number: {missing_number_xor(numbers)}")
