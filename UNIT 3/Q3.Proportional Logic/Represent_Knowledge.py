print("-----PROPOSITIONAL LOGIC SYSTEM-----")

rain = input("Is it raining? (yes/no): ").lower()
cloudy = input("Is it cloudy? (yes/no): ").lower()

if rain == "yes":
    print("\nFact: It is raining.")

if cloudy == "yes":
    print("Fact: It is cloudy.")

if rain == "yes" and cloudy == "yes":
    print("\nConclusion: It may rain heavily.")

elif rain == "yes":
    print("\nConclusion: It is raining.")

elif cloudy == "yes":
    print("\nConclusion: The sky is cloudy.")

else:
    print("\nConclusion: No rain or clouds detected.")
