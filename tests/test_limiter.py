from app.limiter import TokenBucketLimiter


class FakeClock:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


def test_blocks_after_capacity():
    lim = TokenBucketLimiter(2, 1, clock=FakeClock())
    assert lim.allow("a")[0]
    assert lim.allow("a")[0]
    assert not lim.allow("a")[0]


def test_refills_over_time():
    clock = FakeClock()
    lim = TokenBucketLimiter(1, 1, clock=clock)
    assert lim.allow("a")[0]
    assert not lim.allow("a")[0]
    clock.t += 1.1
    assert lim.allow("a")[0]


def test_keys_are_independent():
    lim = TokenBucketLimiter(1, 1, clock=FakeClock())
    assert lim.allow("a")[0]
    assert lim.allow("b")[0]