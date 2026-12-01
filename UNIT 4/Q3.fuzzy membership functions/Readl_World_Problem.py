def low(value):
    if value <= 30:
        return 1.0
    elif value <= 50:
        return (50 - value) / 20
    else:
        return 0.0

def medium(value):
    if value <= 30 or value >= 70:
        return 0.0
    elif value <= 50:
        return (value - 30) / 20
    else:
        return (70 - value) / 20

def high(value):
    if value <= 50:
        return 0.0
    elif value <= 70:
        return (value - 50) / 20
    else:
        return 1.0

productivity = float(input("Enter Productivity (0-100): "))
teamwork = float(input("Enter Teamwork (0-100): "))
punctuality = float(input("Enter Punctuality (0-100): "))

average = (productivity + teamwork + punctuality) / 3

print("\nEmployee Performance Assessment")

print("\nProductivity:")
print("Low:", round(low(productivity), 2))
print("Medium:", round(medium(productivity), 2))
print("High:", round(high(productivity), 2))

print("\nTeamwork:")
print("Low:", round(low(teamwork), 2))
print("Medium:", round(medium(teamwork), 2))
print("High:", round(high(teamwork), 2))

print("\nPunctuality:")
print("Low:", round(low(punctuality), 2))
print("Medium:", round(medium(punctuality), 2))
print("High:", round(high(punctuality), 2))

print("\nOverall Performance:")
print("Low:", round(low(average), 2))
print("Medium:", round(medium(average), 2))
print("High:", round(high(average), 2))

if average <= 30:
    print("Performance Level: Low")
elif average <= 70:
    print("Performance Level: Medium")
else:
    print("Performance Level: High")
