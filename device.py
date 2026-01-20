
from abc import ABC, abstractmethod

class Device(ABC):
    def __init__(self, device_id, device_name):
        self.device_id = device_id
        self.device_name = device_name

    @abstractmethod
    def turnOn(self):
        pass

    @abstractmethod
    def turnOff(self):
        pass
