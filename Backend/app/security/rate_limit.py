import time
from fastapi import HTTPException


class RateLimiter:

    def __init__(self):
        self.requests = {}

    def check(self, ip):

        now = time.time()

        if ip not in self.requests:
            self.requests[ip] = []

        # remove old requests
        self.requests[ip] = [
            t for t in self.requests[ip] if now - t < 60
        ]

        if len(self.requests[ip]) >= 5:
            raise HTTPException(status_code=429, detail="Too many requests")

        self.requests[ip].append(now)