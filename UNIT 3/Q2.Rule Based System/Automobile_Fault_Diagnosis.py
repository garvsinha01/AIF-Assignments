print("-----AUTOMOBILE FAULT DIAGNOSIS-----")

print("\nAnswer the following questions (yes/no):")

engine_noise = input("Is the engine making unusual noise? ").lower()
overheating = input("Is the engine overheating? ").lower()
battery = input("Is the battery weak or dead? ").lower()
starting = input("Is the vehicle difficult to start? ").lower()

# IF-THEN Rules
if battery == "yes" and starting == "yes":
    print("\nDiagnosis: Possible Battery Problem")

elif overheating == "yes":
    print("\nDiagnosis: Possible Cooling System Fault")

elif engine_noise == "yes":
    print("\nDiagnosis: Possible Engine Mechanical Problem")

elif starting == "yes":
    print("\nDiagnosis: Possible Starter Motor Problem")

else:
    print("\nDiagnosis: No matching fault detected")

print("\nPlease consult a qualified mechanic for confirmation.")
