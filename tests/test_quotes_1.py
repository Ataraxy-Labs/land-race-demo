from billing.quotes import checksum_quotes, total_quotes


def test_quotes_1():
    assert len(checksum_quotes(10_000_000)) == 64
    assert total_quotes([1, 2, 3]) == 6
