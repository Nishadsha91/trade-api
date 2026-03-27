import time


class SessionManager:

    def __init__(self):
        self.sessions = {}

    def touch(self, ip):

        if ip not in self.sessions:
            self.sessions[ip] = {
                "created": time.time(),
                "requests": 0
            }

        self.sessions[ip]["requests"] += 1

        return self.sessions[ip]