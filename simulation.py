import simpy
import random

class Process:
    def __init__(self, env, pid, processes, logs):
        self.env = env
        self.pid = pid
        self.processes = processes
        self.waiting_for = None
        self.logs = logs

    def log(self, msg):
        self.logs.append(f"[Time {self.env.now}] {msg}")

    def request(self):
        target = random.choice(self.processes)
        if target.pid != self.pid:
            self.waiting_for = target.pid
            self.log(f"P{self.pid} waiting for P{target.pid}")

    def release(self):
        self.log(f"P{self.pid} released resource")
        self.waiting_for = None

    def run(self):
        while True:
            yield self.env.timeout(random.randint(1, 3))
            self.request()
            yield self.env.timeout(2)
            self.release()


def detect_deadlock(processes, logs):
    visited = set()

    def dfs(start, current, path):
        if current in path:
            return path[path.index(current):]

        path.append(current)

        next_proc = processes[current].waiting_for
        if next_proc is not None:
            return dfs(start, next_proc, path)

        path.pop()
        return None

    for p in processes:
        cycle = dfs(p.pid, p.pid, [])
        if cycle:
            logs.append(f"🚨 DEADLOCK DETECTED: {' → '.join(map(str, cycle))}")
            return True

    return False