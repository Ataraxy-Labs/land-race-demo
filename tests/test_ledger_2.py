from billing.ledger import checksum_ledger, total_ledger


def test_ledger_2():
    assert len(checksum_ledger(10_000_000)) == 64
    assert total_ledger([1, 2, 3]) == 6
