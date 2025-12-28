import logging
import time
from typing import Any, Union



logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)



def fib_iterative(n: int) -> int:
    """Итеративное вычисление n-го числа Фибоначчи (fib(0)=0, fib(1)=1)."""
    if n < 0:
        raise ValueError("n must be >= 0")
    if n <= 1:
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fib_recursive(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def measure_time(func, *args, **kwargs) -> tuple[float, Any]:
    """Замер времени"""
    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    return (end - start), result



Number = Union[int, float]


def recursive_sum(data: Any) -> Number:
    total: Number = 0
    for item in data:
        if isinstance(item, list):
            total += recursive_sum(item)
        else:
            if not isinstance(item, (int, float)):
                raise TypeError(f"Unsupported element type: {type(item).__name__}")
            total += item
    return total


if __name__ == "__main__":
    N = 50

    logger.info("=== Fibonacci: iterative ===")
    t_iter, r_iter = measure_time(fib_iterative, N)
    logger.info(f"fib_iterative({N}) = {r_iter} | time = {t_iter:.6f} sec")

    logger.info("=== Fibonacci: recursive ===")
    logger.info("ВНИМАНИЕ: fib_recursive(50) может считаться очень долго (минуты).")
    t_rec, r_rec = measure_time(fib_recursive, N)
    logger.info(f"fib_recursive({N}) = {r_rec} | time = {t_rec:.6f} sec")

    if t_iter > 0:
        logger.info(f"Iterative faster ~{t_rec / t_iter:.0f}x")

    logger.info("=== Recursive sum of nested list ===")
    lst = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
    s = recursive_sum(lst)
    logger.info(f"List: {lst}")
    logger.info(f"Sum = {s}")