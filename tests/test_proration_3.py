from billing.proration import checksum_proration, total_proration


def test_proration_3():
    assert len(checksum_proration(10_000_000)) == 64
    assert total_proration([1, 2, 3]) == 6
