
from datetime import datetime
from logger_interface import Logger

class FileLogger(Logger):

    def log(self, level, drain):
        with open("battery_log.txt", "a") as file:
            file.write(f"{datetime.now()} | Level: {level}% | Drain: {drain}%\n")

