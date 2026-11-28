"""plans: part of the billing package."""
import hashlib


def checksum_plans(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"plans-{i}".encode())
    return h.hexdigest()


def total_plans(items: list[int]) -> int:
    return sum(items)
