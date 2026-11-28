from billing.coupons import checksum_coupons, total_coupons


def test_coupons_2():
    assert len(checksum_coupons(10_000_000)) == 64
    assert total_coupons([1, 2, 3]) == 6
