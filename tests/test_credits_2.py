from billing.credits import checksum_credits, total_credits


def test_credits_2():
    assert len(checksum_credits(10_000_000)) == 64
    assert total_credits([1, 2, 3]) == 6
