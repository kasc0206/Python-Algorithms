"""Stirling numbers of the first and second kind.

Stirling numbers of the first kind (unsigned) count the number of permutations
of n elements with exactly k cycles.

Stirling numbers of the second kind count the number of ways to partition a
set of n elements into k non-empty subsets.

For more information, refer to:
https://en.wikipedia.org/wiki/Stirling_numbers_of_the_first_kind
https://en.wikipedia.org/wiki/Stirling_numbers_of_the_second_kind
"""


def stirling_numbers_of_the_first_kind(n: int, k: int) -> int:
    """
    Calculate the unsigned Stirling number of the first kind s(n, k).

    s(n, k) counts the number of permutations of n elements with exactly k
    disjoint cycles. Uses the recurrence relation:
    s(n, k) = s(n-1, k-1) + (n-1) * s(n-1, k)

    Args:
        n: Total number of elements (non-negative integer).
        k: Number of cycles (non-negative integer).

    Returns:
        The unsigned Stirling number of the first kind s(n, k).

    Raises:
        TypeError: If n or k is not an integer.
        ValueError: If n < 0, k < 0, or k > n.

    Examples:
    >>> stirling_numbers_of_the_first_kind(0, 0)
    1
    >>> stirling_numbers_of_the_first_kind(5, 0)
    0
    >>> stirling_numbers_of_the_first_kind(5, 1)
    24
    >>> stirling_numbers_of_the_first_kind(5, 2)
    50
    >>> stirling_numbers_of_the_first_kind(5, 3)
    35
    >>> stirling_numbers_of_the_first_kind(5, 5)
    1
    >>> stirling_numbers_of_the_first_kind(3, 2)
    3
    >>> stirling_numbers_of_the_first_kind(4, 2)
    11
    >>> stirling_numbers_of_the_first_kind(6, 3)
    225

    # Error cases
    >>> stirling_numbers_of_the_first_kind(-1, 0)
    Traceback (most recent call last):
        ...
    ValueError: n and k must be non-negative integers, and k cannot exceed n
    >>> stirling_numbers_of_the_first_kind(5, 6)
    Traceback (most recent call last):
        ...
    ValueError: n and k must be non-negative integers, and k cannot exceed n
    >>> stirling_numbers_of_the_first_kind(3.5, 2)
    Traceback (most recent call last):
        ...
    TypeError: Both n and k must be integers
    """
    if not isinstance(n, int) or not isinstance(k, int):
        raise TypeError("Both n and k must be integers")
    if n < 0 or k < 0 or k > n:
        raise ValueError("n and k must be non-negative integers, and k cannot exceed n")

    if n == 0 and k == 0:
        return 1
    if k == 0 or n == 0:
        return 0

    # Use a 1D DP array for efficiency
    dp = [0] * (k + 1)
    dp[0] = 0  # s(1, 0) for the first iteration

    for i in range(1, n + 1):
        # Iterate backwards to avoid overwriting values needed for the recurrence
        prev = 0  # stores dp[j-1] from the previous iteration
        for j in range(1, min(i, k) + 1):
            temp = dp[j]
            dp[j] = prev + (i - 1) * dp[j]
            prev = temp
        if i <= k:
            dp[i] = 1  # s(i, i) = 1

    return dp[k]


def stirling_numbers_of_the_second_kind(n: int, k: int) -> int:
    """
    Calculate the Stirling number of the second kind S(n, k).

    S(n, k) counts the number of ways to partition a set of n elements into
    k non-empty subsets. Uses the recurrence relation:
    S(n, k) = S(n-1, k-1) + k * S(n-1, k)

    Args:
        n: Total number of elements (non-negative integer).
        k: Number of subsets (non-negative integer).

    Returns:
        The Stirling number of the second kind S(n, k).

    Raises:
        TypeError: If n or k is not an integer.
        ValueError: If n < 0, k < 0, or k > n.

    Examples:
    >>> stirling_numbers_of_the_second_kind(0, 0)
    1
    >>> stirling_numbers_of_the_second_kind(5, 0)
    0
    >>> stirling_numbers_of_the_second_kind(5, 1)
    1
    >>> stirling_numbers_of_the_second_kind(5, 2)
    15
    >>> stirling_numbers_of_the_second_kind(5, 3)
    25
    >>> stirling_numbers_of_the_second_kind(5, 5)
    1
    >>> stirling_numbers_of_the_second_kind(3, 2)
    3
    >>> stirling_numbers_of_the_second_kind(4, 3)
    6
    >>> stirling_numbers_of_the_second_kind(6, 3)
    90
    >>> stirling_numbers_of_the_second_kind(7, 4)
    350

    # Error cases
    >>> stirling_numbers_of_the_second_kind(-1, 0)
    Traceback (most recent call last):
        ...
    ValueError: n and k must be non-negative integers, and k cannot exceed n
    >>> stirling_numbers_of_the_second_kind(5, 6)
    Traceback (most recent call last):
        ...
    ValueError: n and k must be non-negative integers, and k cannot exceed n
    >>> stirling_numbers_of_the_second_kind(3.5, 2)
    Traceback (most recent call last):
        ...
    TypeError: Both n and k must be integers
    """
    if not isinstance(n, int) or not isinstance(k, int):
        raise TypeError("Both n and k must be integers")
    if n < 0 or k < 0 or k > n:
        raise ValueError("n and k must be non-negative integers, and k cannot exceed n")

    if n == 0 and k == 0:
        return 1
    if k == 0 or n == 0:
        return 0

    # Use a 1D DP array for efficiency
    dp = [0] * (k + 1)

    for i in range(1, n + 1):
        # Iterate backwards to avoid overwriting values needed for the recurrence
        prev = 0  # stores dp[j-1] from the previous iteration
        for j in range(1, min(i, k) + 1):
            temp = dp[j]
            dp[j] = prev + j * dp[j]
            prev = temp
        if i <= k:
            dp[i] = 1  # S(i, i) = 1

    return dp[k]


if __name__ == "__main__":
    import doctest

    doctest.testmod()
