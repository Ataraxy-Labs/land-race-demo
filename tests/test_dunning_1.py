from billing.dunning import checksum_dunning, total_dunning


def test_dunning_1():
    assert len(checksum_dunning(10_000_000)) == 64
    assert total_dunning([1, 2, 3]) == 6
