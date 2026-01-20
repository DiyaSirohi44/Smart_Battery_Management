# system.py
from device import Device

class SmartBatterySystem(Device):

    def __init__(self, device_id, device_name, battery, logger):
        super().__init__(device_id, device_name)
        self.battery = battery
        self.logger = logger

    def turnOn(self):
        print(self.device_name, "is ON")

    def turnOff(self):
        print(self.device_name, "is OFF")

    def processDrain(self, mode):
        level = self.battery.getLevel()

        if level <= 20:
            print("Power Saving Mode ON (2% drain)")
            drain = 2
        elif mode == "1":
            drain = 5
        elif mode == "2":
            drain = 10
        else:
            drain = 5

        self.battery.applyDrain(drain)
        self.logger.log(self.battery.getLevel(), drain)
