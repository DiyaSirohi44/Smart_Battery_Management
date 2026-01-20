

class Battery:
    def __init__(self, level):
        self.__level = level   # private variable

    def getLevel(self):
        return self.__level

    def setLevel(self, level):
        self.__level = level

    def applyDrain(self, drain):
        self.__level -= drain
        if self.__level < 0:
            self.__level = 0
