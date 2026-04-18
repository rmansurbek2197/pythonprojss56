class CircuitBreaker:
    def __init__(self, threshold, timeout):
        self.threshold = threshold
        self.timeout = timeout
        self.failure_count = 0
        self.circuit_open_until = 0

    def is_circuit_open(self):
        return self.circuit_open_until > 0

    def reset(self):
        self.failure_count = 0
        self.circuit_open_until = 0

    def try_execute(self, func):
        if self.is_circuit_open():
            if self.circuit_open_until < time.time():
                self.reset()
            else:
                raise Exception("Circuit is open")
        try:
            return func()
        except Exception as e:
            self.failure_count += 1
            if self.failure_count >= self.threshold:
                self.circuit_open_until = time.time() + self.timeout
            raise e

import time
import random

def example_function():
    if random.random() < 0.5:
        raise Exception("Example exception")
    return "Example result"

circuit_breaker = CircuitBreaker(3, 10)
for i in range(10):
    try:
        result = circuit_breaker.try_execute(example_function)
        print(result)
    except Exception as e:
        print(str(e))