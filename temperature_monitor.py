# Temperature Monitor - For Car / Robot Sensor

temperatures = []
car_is_on = True

while car_is_on:
    user_input = input("Enter temperature (or type 'stop' to finish): ")

    if user_input == "stop":
        break

    t = int(user_input)
    temperatures.append(t)
    print("All temperatures:", temperatures)

    if t >= 50:
        print("CRITICAL! Temperature is too high!")
    elif t > 30:
        print("WARNING! Temperature is high.")
    else:
        print("NORMAL")

print("Monitoring stopped.")
print("Final temperatures:", temperatures)
