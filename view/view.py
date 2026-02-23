from operator import index
import tkinter as tk

from appLogic import AppLogic

SAMPLE_RATE = 100  # milliseconds
LABEL_SIZE = 24
COL_COUNT = 2

class View(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.parent.after(SAMPLE_RATE, lambda: self.logData())
        self.appLogic = AppLogic()
        self.create_widgets()
        self.update_labels()

    def create_widgets(self):
        self.value_labels = []
        for index, sensor in enumerate(self.appLogic.sensors):
            col = index % COL_COUNT
            row = (index // COL_COUNT) * 2 + 1
            labelName = tk.Label(self, text=sensor.name, font=("Arial", LABEL_SIZE))
            labelValue = tk.Label(self, text=f"{sensor.read_value():.2f}", font=("Arial", LABEL_SIZE))
            self.value_labels.append(labelValue)
            labelName.grid(row=row, column=col, padx=20, pady=10)
            labelValue.grid(row=row+1, column=col, padx=20, pady=10)

        self.logButton = tk.Button(self, text="Start Logging", command=self.ChangeLogState)
        self.logButton.grid(row=0, column=0, columnspan=COL_COUNT, pady=10)

    def ChangeLogState(self):
        if self.appLogic.isLoggingData:
            self.logButton.config(text="Start Logging")
        else:
            self.logButton.config(text="Stop Logging")
        self.appLogic.ChangeLogState()

    def logData(self):
        self.appLogic.logData()
        self.parent.after(SAMPLE_RATE, lambda: self.logData())

    def update_labels(self):
        for label, sensor in zip(self.value_labels, self.appLogic.sensors):
            label.config(text=f"{sensor.read_value():.2f}")
        self.parent.after(SAMPLE_RATE, lambda: self.update_labels())
