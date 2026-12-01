temperature = float(input("Enter room temperature (°C): "))

if temperature >= 30:
    crisp_result = "Hot"
else:
    crisp_result = "Not Hot"

def fuzzy_hot(temp):
    if temp <= 20:
        return 0.0
    elif temp <= 35:
        return (temp - 20) / 15
    else:
        return 1.0

membership = fuzzy_hot(temperature)

if membership >= 0.7:
    fuzzy_result = "Hot"
elif membership >= 0.3:
    fuzzy_result = "Moderately Hot"
else:
    fuzzy_result = "Not Hot"

print("\n--- Decision Making Comparison ---")

print("Crisp Logic Result:", crisp_result)
print("Fuzzy Logic Membership:", round(membership, 2))
print("Fuzzy Logic Result:", fuzzy_result)
