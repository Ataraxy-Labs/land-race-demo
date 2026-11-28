from billing.invoices import checksum_invoices
from billing.tax import apply_tax


def test_eu_vat():
    assert len(checksum_invoices(10_000_000)) == 64
    assert apply_tax(5_000, 'DE') == 5_400
