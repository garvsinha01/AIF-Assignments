def fuzzy_control(temp):

    if temp <= 20:
        low = 1.0
    elif temp <= 30:
        low = (30 - temp) / 10
    else:
        low = 0.0

    if temp <= 20 or temp >= 40:
        medium = 0.0
    elif temp <= 30:
        medium = (temp - 20) / 10
    else:
        medium = (40 - temp) / 10

    if temp <= 30:
        high = 0.0
    elif temp <= 40:
        high = (temp - 30) / 10
    else:
        high = 1.0

    low_speed = low
    medium_speed = medium
    high_speed = high

    numerator = (low_speed * 0 +
                 medium_speed * 50 +
                 high_speed * 100)

    denominator = low_speed + medium_speed + high_speed

    if denominator == 0:
        fan_speed = 0
    else:
        fan_speed = numerator / denominator

    return low, medium, high, fan_speed


temp = float(input("Enter room temperature (°C): "))

low, medium, high, speed = fuzzy_control(temp)

print("\nFuzzy Inference System Results")
print("Low Temperature Membership:", round(low, 2))
print("Medium Temperature Membership:", round(medium, 2))
print("High Temperature Membership:", round(high, 2))

print("Fan Speed:", round(speed, 2), "%")

if speed <= 30:
    print("Fan Status: Low Speed")
elif speed <= 70:
    print("Fan Status: Medium Speed")
else:
    print("Fan Status: High Speed")
