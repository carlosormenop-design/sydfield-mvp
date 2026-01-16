import os
import time
from collections import defaultdict, deque

RATE_LIMIT_PER_MINUTE = int(os.getenv("RATE_LIMIT_PER_MINUTE", "20"))

class SimpleRateLimiter:
    def __init__(self, per_minute: int):
        self.per_minute = per_minute
        self.buckets = defaultdict(deque)

    def allow(self, key: str) -> bool:
        now = time.time()
        q = self.buckets[key]
        while q and now - q[0] > 60:
            q.popleft()
        if len(q) >= self.per_minute:
            return False
        q.append(now)
        return True

limiter = SimpleRateLimiter(RATE_LIMIT_PER_MINUTE)
