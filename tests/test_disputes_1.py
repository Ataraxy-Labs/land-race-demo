from billing.disputes import checksum_disputes, total_disputes


def test_disputes_1():
    assert len(checksum_disputes(10_000_000)) == 64
    assert total_disputes([1, 2, 3]) == 6
