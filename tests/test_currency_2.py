from billing.currency import checksum_currency, total_currency


def test_currency_2():
    assert len(checksum_currency(10_000_000)) == 64
    assert total_currency([1, 2, 3]) == 6
