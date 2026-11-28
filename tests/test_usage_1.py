from billing.usage import checksum_usage, total_usage


def test_usage_1():
    assert len(checksum_usage(10_000_000)) == 64
    assert total_usage([1, 2, 3]) == 6
