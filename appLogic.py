import csv
from datetime import datetime
import os
from model.sensor.mockSensor import MockSensor
from model.sensor.differenceSensor import DifferenceSensor

class AppLogic:
    def __init__(self):
        self.isLoggingData = False

        sensor1 = MockSensor("Sensor 1", 0, 3.3)
        sensor2 = MockSensor("Sensor 2", 0, 3.3)

        self.sensors = []
        self.sensors.append(sensor1)
        self.sensors.append(sensor2)
        self.sensors.append(MockSensor("Sensor 3", 0, 3.3))
        self.sensors.append(DifferenceSensor("Difference Sensor", sensor1, sensor2))


    def ChangeLogState(self):
        if self.isLoggingData:
            self.file.close()
        else:
            self.startLogging()
        self.isLoggingData = not self.isLoggingData

    def startLogging(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        output_dir = os.path.join(base_dir, "output")
        os.makedirs(output_dir, exist_ok=True)

        fileName = os.path.join(output_dir, f"sensor_data{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")

        self.file = open(fileName, 'a', newline='')
        self.writer = csv.writer(self.file)

        header = ['Timestamp'] + [sensor.name for sensor in self.sensors]
        self.writer.writerow(header)   

    def logData(self):
        if self.isLoggingData:
            logEntry = self.create_log_entry()
            row = logEntry.split(', ')
            self.writer.writerow(row)

    def create_log_entry(self):
        entry = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

        for sensor in self.sensors:
            value = sensor.read_value() 
            entry += f", {value:.2f}"

        return entry