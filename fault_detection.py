temperature = float(input("Enter battery temperature: "))
voltage = float(input("Enter battery voltage: "))

if temperature > 45:
    print("Warning: High Battery Temperature!")

elif voltage < 250:
    print("Warning: Low Voltage!")

else:
    print("Battery Condition Normal")
