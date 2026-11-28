# Welcome message
print("=== PATIENT INTAKE SYSTEM ===")
print("Welcome to the registration system!")
# Patient Data collection and processing
patient_name = input("What's your name?: ")
patient_age = input("What's your age?: ")
patient_sex = input("What's your gender?(W: For Women/M: For Men): ")
patient_id = input("What's your Patient ID: ")
chief_complaint = input("What's your reason for consultation?: ")
medical_history = input("What's your medical history?: ")
# Data processing
name_length = len(patient_name)
id_length = len(patient_id)
# Patient summary
print("=============================\nPATIENT SUMMARY")
print(
    "Patient name: " + patient_name +
    "\nPatient age: " + patient_age +
    "\nPatient sex: " + patient_sex +
    "\nPatient ID: " + patient_id +
    "\nChief complaint: " + chief_complaint +
    "\nMedical history: " + medical_history)

print("Name length: " + str(name_length) +
      " characters\nID length: " + str(id_length) +
      " characters")
print("Registration completed successfully.")