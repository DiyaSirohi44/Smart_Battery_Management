# ui.py

class UserInterface:

    def getInitialBattery(self):
        while True:
            value = input("Enter initial battery (0-100): ")

            if value.isdigit():
                value = int(value)
                if 0 <= value <= 100:
                    return value
                else:
                    print("Enter number between 0 and 100.")
            else:
                print("Please enter a valid number.")

    def getUsageMode(self):
        print("\n1. Normal Use (5% drain)")
        print("2. Heavy Use (10% drain)")
        return input("Choose mode: ")

    # ✅ ADD THIS FUNCTION
    def showStatus(self, level):
        print(f"Current Battery Level: {level}%")
