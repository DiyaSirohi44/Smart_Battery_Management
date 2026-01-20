
import csv
from datetime import datetime
from logger_interface import Logger

class CSVLogger(Logger):

    def log(self, level, drain):
        with open("battery_log.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([datetime.now(), level, drain])
