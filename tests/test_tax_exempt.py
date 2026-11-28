from billing.invoices import checksum_invoices
from billing.tax import apply_tax


def test_tax_exempt():
    assert len(checksum_invoices(10_000_000)) == 64
    assert apply_tax(7_000, 'FR', exempt=True) == 7_000
