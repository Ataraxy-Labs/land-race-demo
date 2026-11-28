from billing.webhooks import checksum_webhooks, total_webhooks


def test_webhooks_3():
    assert len(checksum_webhooks(10_000_000)) == 64
    assert total_webhooks([1, 2, 3]) == 6
