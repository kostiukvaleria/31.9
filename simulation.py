import random
import threading
import queue

class Spectator:
    def __init__(self, arrival_time):
        self.arrival_time = arrival_time
        self.finish_time = None


def turnstile_worker(q, t1):
    current_time = -float("inf")

    while True:
        try:
            spectator = q.get_nowait()
        except queue.Empty:
            return

        arrival = spectator.arrival_time
        current_time = max(current_time, arrival)

        service_time = random.uniform(1, t1)
        finish = current_time + service_time

        spectator.finish_time = finish
        current_time = finish

        q.task_done()


def run_simulation(N, m, t1, T):
    spectators = []

    for _ in range(N):
        arrival = random.uniform(-T, 0)
        spectators.append(Spectator(arrival))

    spectators.sort(key=lambda s: s.arrival_time)

    q = queue.Queue()

    for s in spectators:
        q.put(s)

    threads = []

    for _ in range(m):
        t = threading.Thread(target=turnstile_worker, args=(q, t1))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    passed = sum(1 for s in spectators if s.finish_time <= 0)

    return passed / N


def find_min_time(N, m, t1, simulations=200):
    T = 1

    while True:
        results = []

        for _ in range(simulations):
            p = run_simulation(N, m, t1, T)
            results.append(p)

        avg = sum(results) / len(results)

        if avg >= 0.9:
            return T

        T += 1
