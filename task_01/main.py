from typing import Callable

def caching_fibonacci() -> Callable[[int], int]:
    """Return a Fibonacci function that caches computed values in a closure."""
    cache: dict[int, int] = {}

    def fibonacci(n: int) -> int:
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n not in cache:
            cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci
