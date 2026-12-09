from abc import ABC, abstractmethod

class Sensor(ABC):

    @abstractmethod
    def get_data(self):
        pass

    @abstractmethod
    def get_reading(self):
        pass

class PHSensor(Sensor):

    def get_data(self):
        return "7.2 pH (Neutral)"

    def get_reading(self):
        print(f'[pH Sensor] Reading: {self.get_data()}')

class TempSensor(Sensor):

    def get_data(self):
        return "24.5°C"

    def get_reading(self):
        print(f'[Temperature Sensor] Reading: {self.get_data()}')

for my_sensor in (PHSensor(), TempSensor()):
    my_sensor.get_data()
    my_sensor.get_reading()
