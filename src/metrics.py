
import time
from typing import Callable, Any


def measure_execution(
    function: Callable,
    *args,
    **kwargs
) -> tuple[Any, float]:
    """Run a function and return its result and execution time."""

    start_time = time.perf_counter()

    result = function(*args, **kwargs)

    end_time = time.perf_counter()

    elapsed_seconds = end_time - start_time

    return result, elapsed_seconds


def calculate_throughput(
    total_calls: int,
    elapsed_seconds: float
) -> float:
    """Calculate conversations processed per second."""

    if elapsed_seconds <= 0:
        return 0.0

    return total_calls / elapsed_seconds
