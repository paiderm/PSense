import random

class MockSensor:
    def __init__(self, name, range_min=0, range_max=100):
        self.name = name
        self.range_min = range_min
        self.range_max = range_max

    def read_value(self):
        return random.uniform(self.range_min, self.range_max)