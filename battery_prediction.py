battery = float(input("Enter battery percentage: "))

if battery <= 20:
    print("Low Battery! Find a charging station.")
elif battery <= 50:
    print("Battery is moderate.")
else:
    print("Battery level is good.")
