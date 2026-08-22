from datetime import datetime

class Person:
    def __init__(self, name):
        self.name = name

    def show_info(self):
        pass


class Patient(Person):
    def __init__(self, patient_id, name, age, gender):
        super().__init__(name)
        self.patient_id = patient_id
        self.age = age
        self.gender = gender

    def show_info(self):
        return f"ID: {self.patient_id}, Name: {self.name}, Age: {self.age}, Gender: {self.gender}"

class Doctor(Person):
    def __init__(self, doctor_id, name, specialization):
        super().__init__(name)
        self.doctor_id = doctor_id
        self.specialization = specialization

    def show_info(self):
        return f"Doctor ID: {self.doctor_id}, Name: {self.name}, Specialization: {self.specialization}"


class Appointment:
    def __init__(self, app_id, patient_id, doctor_id, date):
        self.app_id = app_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date

    def __str__(self):
        return f"{self.app_id} | Patient: {self.patient_id} | Doctor: {self.doctor_id} | Date: {self.date}"

class MedicalRecord:
    def __init__(self, patient_id, diagnosis, treatment):
        self.patient_id = patient_id
        self.diagnosis = diagnosis
        self.treatment = treatment

    def __str__(self):
        return f"Patient ID: {self.patient_id}, Diagnosis: {self.diagnosis}, Treatment: {self.treatment}"

class Invoice:
    def __init__(self, invoice_id, patient_name, amount):
        self.invoice_id = invoice_id
        self.patient_name = patient_name
        self.amount = amount

    def generate_invoice(self):
        return f"""
========== INVOICE ==========
Invoice ID : {self.invoice_id}
Patient    : {self.patient_name}
Amount     : ${self.amount}
Date       : {datetime.now().strftime('%Y-%m-%d')}
=============================
"""

def save_patient(patient):
    with open("patients.txt", "a") as file:
        file.write(
            f"{patient.patient_id},{patient.name},{patient.age},{patient.gender}\n"
        )


def view_patients():
    try:
        with open("patients.txt", "r") as file:
            print("\n--- Patient List ---")
            print(file.read())
    except FileNotFoundError:
        print("No patient records found.")


def save_appointment(appointment):
    with open("appointments.txt", "a") as file:
        file.write(
            f"{appointment.app_id},{appointment.patient_id},{appointment.doctor_id},{appointment.date}\n"
        )


def save_prescription(record):
    with open("prescriptions.txt", "a") as file:
        file.write(
            f"{record.patient_id},{record.diagnosis},{record.treatment}\n"
        )

while True:
    print("\n===== Hospital Patient Management System =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Create Appointment")
    print("4. Add Medical Record")
    print("5. Generate Invoice")
    print("6. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        try:
            pid = input("Patient ID: ")
            name = input("Name: ")
            age = int(input("Age: "))
            gender = input("Gender: ")

            patient = Patient(pid, name, age, gender)
            save_patient(patient)

            print("Patient added successfully!")

        except ValueError:
            print("Invalid age!")

    # View Patients
    elif choice == "2":
        view_patients()
    elif choice == "3":
        app_id = input("Appointment ID: ")
        patient_id = input("Patient ID: ")
        doctor_id = input("Doctor ID: ")
        date = input("Date (YYYY-MM-DD): ")

        appointment = Appointment(
            app_id,
            patient_id,
            doctor_id,
            date
        )

        save_appointment(appointment)
        print("Appointment created successfully!")

    elif choice == "4":
        patient_id = input("Patient ID: ")
        diagnosis = input("Diagnosis: ")
        treatment = input("Treatment: ")

        record = MedicalRecord(
            patient_id,
            diagnosis,
            treatment
        )

        save_prescription(record)
        print("Medical record saved!")
    elif choice == "5":
        invoice_id = input("Invoice ID: ")
        patient_name = input("Patient Name: ")
        amount = float(input("Amount: "))

        invoice = Invoice(
            invoice_id,
            patient_name,
            amount
        )

        print(invoice.generate_invoice())

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")