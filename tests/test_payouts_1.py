from billing.payouts import checksum_payouts, total_payouts


def test_payouts_1():
    assert len(checksum_payouts(10_000_000)) == 64
    assert total_payouts([1, 2, 3]) == 6
