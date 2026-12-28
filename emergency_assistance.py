battery = float(input("Enter battery percentage: "))

if battery <= 10:
    print("EMERGENCY!")
    print("Stop the vehicle safely.")
    print("Contact roadside assistance.")

elif battery <= 20:
    print("Low Battery!")
    print("Find a nearby charging station.")

else:
    print("Battery is sufficient.")
    print("Continue your journey safely.")
