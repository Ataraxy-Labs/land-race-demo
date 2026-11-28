from billing.refunds import checksum_refunds, total_refunds


def test_refunds_3():
    assert len(checksum_refunds(10_000_000)) == 64
    assert total_refunds([1, 2, 3]) == 6
