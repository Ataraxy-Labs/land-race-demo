"""coupons: part of the billing package."""
import hashlib


def checksum_coupons(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"coupons-{i}".encode())
    return h.hexdigest()


def total_coupons(items: list[int]) -> int:
    return sum(items)
