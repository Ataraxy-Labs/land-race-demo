from billing.meters import checksum_meters, total_meters


def test_meters_2():
    assert len(checksum_meters(10_000_000)) == 64
    assert total_meters([1, 2, 3]) == 6
