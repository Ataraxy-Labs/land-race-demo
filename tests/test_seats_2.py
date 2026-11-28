from billing.seats import checksum_seats, total_seats


def test_seats_2():
    assert len(checksum_seats(10_000_000)) == 64
    assert total_seats([1, 2, 3]) == 6
