print("-----MEDICAL DIAGNOSIS ASSISTANT-----")

print("\nEnter your symptoms (yes/no):")

fever = input("Do you have fever? ").lower()
cough = input("Do you have cough? ").lower()
sneezing = input("Do you have sneezing? ").lower()
runny_nose = input("Do you have runny nose? ").lower()
body_pain = input("Do you have body pain? ").lower()
headache = input("Do you have headache? ").lower()
nausea = input("Do you have nausea? ").lower()
breathing = input("Do you have difficulty breathing? ").lower()

print("\nPossible Diagnosis:")

if fever == "yes" and cough == "yes":
    print("Possible condition: Flu")

if sneezing == "yes" and runny_nose == "yes":
    print("Possible condition: Common Cold")

if fever == "yes" and body_pain == "yes":
    print("Possible condition: Viral Infection")

if headache == "yes" and nausea == "yes":
    print("Possible condition: Migraine")

if fever == "yes" and cough == "yes" and breathing == "yes":
    print("Warning: Possible respiratory infection.")
    print("Seek urgent medical attention.")

print("\nDiagnosis process completed.")
print("Consult a qualified doctor for medical diagnosis.")
