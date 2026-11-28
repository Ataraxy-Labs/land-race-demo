from billing.plans import checksum_plans, total_plans


def test_plans_3():
    assert len(checksum_plans(10_000_000)) == 64
    assert total_plans([1, 2, 3]) == 6
