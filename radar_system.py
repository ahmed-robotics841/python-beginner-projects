# Radar System - Detects speeding cars
# By: Ahmed - CS Student at Harbin Engineering University

cars_numbers = []
cars_speed = []
fines = []

radar_is_on = True

while radar_is_on:
    car = input("Enter car number (or type 'stop' to finish): ")

    if car == "stop":
        radar_is_on = False
        break

    speed = int(input("Enter car speed: "))

    cars_numbers.append(car)
    cars_speed.append(speed)

    if speed > 100:
        print("Car speed is too high! Fine added.")
        fines.append(car)
    else:
        print("Car speed is ok.")

    print("All cars:", cars_numbers)
    print("All speeds:", cars_speed)
    print("Fined cars:", fines)
    print("----")

print("Radar stopped. Final report:")
print("Total cars:", len(cars_numbers))
print("Fined cars:", fines)
