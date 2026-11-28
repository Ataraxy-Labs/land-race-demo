from billing.discounts import checksum_discounts, total_discounts


def test_discounts_3():
    assert len(checksum_discounts(10_000_000)) == 64
    assert total_discounts([1, 2, 3]) == 6
