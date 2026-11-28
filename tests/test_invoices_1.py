from billing.invoices import checksum_invoices, total_invoices


def test_invoices_1():
    assert len(checksum_invoices(10_000_000)) == 64
    assert total_invoices([1, 2, 3]) == 6
