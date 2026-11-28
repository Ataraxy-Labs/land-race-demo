from billing.receipts import checksum_receipts, total_receipts


def test_receipts_2():
    assert len(checksum_receipts(10_000_000)) == 64
    assert total_receipts([1, 2, 3]) == 6
