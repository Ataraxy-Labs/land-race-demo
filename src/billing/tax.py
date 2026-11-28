RATES = {"IN": 0.18, "DE": 0.19, "FR": 0.20, "GB": 0.20, "US": 0.0, "JP": 0.10, "PH": 0.12, "AU": 0.10, "CA": 0.05}


def rate_for(region: str) -> float:
    return RATES.get(region, 0.0)


def apply_tax(subtotal_cents: int, region: str, exempt: bool = False) -> int:
    if exempt:
        return subtotal_cents
    return subtotal_cents + round(subtotal_cents * 0.08)
