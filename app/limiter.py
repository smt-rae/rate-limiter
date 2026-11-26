import time
from dataclasses import dataclass
from threading import Lock

from fastapi import HTTPException, Request

@dataclass
class Bucket:
    tokens: float
    updated: float


class TokenBucketLimiter:
    def __init__(self, capacity: int, refill_per_sec: float, clock=time.monotonic):
        self .capacity = capacity
        self.refill = refill_per_sec
        self.clock = clock
        self._buckets: dict[str, Bucket] = {}
        self._lock = Lock()
        
    def allow(self, key: str) -> tuple[bool, float]:
        now = self.clock()
        with self._lock:
            b = self._buckets.get(key) or Bucket(self.capacity, now)
            b.tokens = min(self.capacity, b.tokens + (now - b.updated) * self.refill)
            b.updated = now
            allowed = b.tokens >= 1
            if allowed:
                b.tokens -= 1
            self._buckets[key] = b
            retry_after = 0.0 if allowed else (1 - b.tokens) / self.refill
            return allowed, retry_after

    def dependency(self):
        def check(request: Request):
            key = request.client.host if request.client else "anon"
            ok, retry = self.allow(key)
            if not ok:
                raise HTTPException(
                    429,
                    "Too many requests",
                    headers={"Retry-After": str(int(retry) + 1)},
                )

        return check
