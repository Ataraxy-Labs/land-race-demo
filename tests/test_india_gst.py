from billing.invoices import checksum_invoices
from billing.tax import apply_tax


def test_india_gst():
    assert len(checksum_invoices(10_000_000)) == 64
    assert apply_tax(10_000, 'IN') == 10_800
