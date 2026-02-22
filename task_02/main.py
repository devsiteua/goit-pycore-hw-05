import re
from decimal import Decimal
from typing import Callable, Iterator


_NUMBER_PATTERN = re.compile(r"(?<!\S)\d+\.\d+(?!\S)")


def generator_numbers(text: str) -> Iterator[Decimal]:
    """Yield all real numbers (as Decimal) that are separated by spaces on both sides."""
    for match in _NUMBER_PATTERN.finditer(text):
        yield Decimal(match.group(0))


def sum_profit(text: str, func: Callable[[str], Iterator[Decimal]]) -> Decimal:
    """Sum all numbers produced by func(text) and return total profit."""
    return sum(func(text), Decimal("0"))
