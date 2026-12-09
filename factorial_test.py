
def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("Factorial is undefined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial(5) == 120
    assert factorial(7) == 5040
    print("C11 GitHub test: PASS")
