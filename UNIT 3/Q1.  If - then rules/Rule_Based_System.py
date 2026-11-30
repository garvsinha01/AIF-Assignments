
print("-----RULE-BASED EXPERT SYSTEM------)


print("\nAnswer the following questions (yes/no):")

fever = input("Do you have fever? ").lower()
cough = input("Do you have cough? ").lower()
sneezing = input("Do you have sneezing? ").lower()
headache = input("Do you have headache? ").lower()


if fever == "yes" and cough == "yes":
    print("\nResult: Possible Flu")

elif sneezing == "yes" and cough == "yes":
    print("\nResult: Possible Common Cold")

elif headache == "yes" and fever == "yes":
    print("\nResult: Possible Viral Infection")

elif sneezing == "yes":
    print("\nResult: Possible Allergy")

else:
    print("\nResult: No matching rule found")
