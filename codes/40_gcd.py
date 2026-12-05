"""Program 40: Find the Greatest Common Divisor (GCD)."""

import math


def gcd(a: int, b: int) -> int:
    """Return the GCD of a and b."""
    return math.gcd(a, b)


if __name__ == "__main__":
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(f"GCD of {a} and {b} is {gcd(a, b)}")
