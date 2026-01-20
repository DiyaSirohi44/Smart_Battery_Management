

from battery import Battery
from csv_logger import CSVLogger
from ui import UserInterface
from system import SmartBatterySystem

ui = UserInterface()

# Objects shown in UML
battery1 = Battery(ui.getInitialBattery())
csvLogger1 = CSVLogger()

system1 = SmartBatterySystem(
    device_id=1,
    device_name="Home Battery Monitor",
    battery=battery1,
    logger=csvLogger1
)

system1.turnOn()

while battery1.getLevel() > 0:
    ui.showStatus(battery1.getLevel())

    if battery1.getLevel() > 20:
        mode = ui.getUsageMode()
    else:
        mode = None

    system1.processDrain(mode)

    cont = input("Continue? (yes/no): ")
    if cont.lower() != "yes":
        break

system1.turnOff()
