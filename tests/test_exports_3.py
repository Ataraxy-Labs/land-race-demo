from billing.exports import checksum_exports, total_exports


def test_exports_3():
    assert len(checksum_exports(10_000_000)) == 64
    assert total_exports([1, 2, 3]) == 6
