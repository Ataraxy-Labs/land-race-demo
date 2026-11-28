"""webhooks: part of the billing package."""
import hashlib


def checksum_webhooks(n: int) -> str:
    h = hashlib.sha256()
    for i in range(n):
        h.update(f"webhooks-{i}".encode())
    return h.hexdigest()


def total_webhooks(items: list[int]) -> int:
    return sum(items)
