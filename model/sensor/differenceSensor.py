class DifferenceSensor:
    def __init__(self, name, sensor1, sensor2):
        self.name = name
        self.sensor1 = sensor1
        self.sensor2 = sensor2

    def read_value(self):
        return self.sensor1.read_value() - self.sensor2.read_value()
