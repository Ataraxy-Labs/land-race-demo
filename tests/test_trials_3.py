from billing.trials import checksum_trials, total_trials


def test_trials_3():
    assert len(checksum_trials(10_000_000)) == 64
    assert total_trials([1, 2, 3]) == 6
