import sys
import sqlite3

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem
)
from PyQt5.QtGui import QIcon
from PyQt5.uic import loadUi


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("hospital.db")
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS doctors (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                specialty TEXT NOT NULL
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS patients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                disease TEXT NOT NULL
            )
        """)

        self.conn.commit()

    def add_doctor(self, name, specialty):
        self.cursor.execute(
            "INSERT INTO doctors (name, specialty) VALUES (?, ?)",
            (name, specialty)
        )
        self.conn.commit()

    def add_patient(self, name, age, disease):
        self.cursor.execute(
            "INSERT INTO patients (name, age, disease) VALUES (?, ?, ?)",
            (name, age, disease)
        )
        self.conn.commit()

    def get_doctors(self, search=""):
        query = """
            SELECT * FROM doctors
            WHERE name LIKE ? OR specialty LIKE ?
        """

        self.cursor.execute(
            query,
            (f"%{search}%", f"%{search}%")
        )

        return self.cursor.fetchall()

    def get_patients(self, search=""):
        query = """
            SELECT * FROM patients
            WHERE name LIKE ? OR disease LIKE ?
        """

        self.cursor.execute(
            query,
            (f"%{search}%", f"%{search}%")
        )

        return self.cursor.fetchall()


class HospitalApp(QMainWindow):
    def __init__(self):
        super().__init__()

        loadUi("hospital.ui", self)

        self.db = Database()

        # Set icons
        self.addDoctorButton.setIcon(
            QIcon("icons/add_doctor.png")
        )

        self.addPatientButton.setIcon(
            QIcon("icons/add_patient.png")
        )

        self.searchDoctorButton.setIcon(
            QIcon("icons/search.png")
        )

        self.searchPatientButton.setIcon(
            QIcon("icons/search.png")
        )

        # Button connections
        self.addDoctorButton.clicked.connect(self.add_doctor)
        self.addPatientButton.clicked.connect(self.add_patient)
        self.searchDoctorButton.clicked.connect(self.search_doctor)
        self.searchPatientButton.clicked.connect(self.search_patient)

        # Load existing data
        self.load_data()

        # Apply styling
        self.apply_styles()

    def apply_styles(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f0f0;
            }

            QPushButton {
                background-color: #3498db;
                color: white;
                border-radius: 5px;
                padding: 5px;
            }

            QPushButton:hover {
                background-color: #2980b9;
            }

            QLineEdit, QTextEdit {
                border: 1px solid #ccc;
                border-radius: 5px;
                padding: 5px;
            }

            QTableWidget {
                background-color: white;
                border-radius: 5px;
                padding: 5px;
            }
        """)

    def load_data(self, doctor_search="", patient_search=""):
        # Load doctors
        self.doctorsTable.setRowCount(0)

        doctors = self.db.get_doctors(doctor_search)

        for row_index, doctor in enumerate(doctors):
            self.doctorsTable.insertRow(row_index)

            self.doctorsTable.setItem(
                row_index,
                0,
                QTableWidgetItem(doctor[1])
            )

            self.doctorsTable.setItem(
                row_index,
                1,
                QTableWidgetItem(doctor[2])
            )

        # Load patients
        self.patientsTable.setRowCount(0)

        patients = self.db.get_patients(patient_search)

        for row_index, patient in enumerate(patients):
            self.patientsTable.insertRow(row_index)

            self.patientsTable.setItem(
                row_index,
                0,
                QTableWidgetItem(patient[1])
            )

            self.patientsTable.setItem(
                row_index,
                1,
                QTableWidgetItem(str(patient[2]))
            )

            self.patientsTable.setItem(
                row_index,
                2,
                QTableWidgetItem(patient[3])
            )

    def add_doctor(self):
        name = self.doctorNameInput.text().strip()
        specialty = self.doctorSpecialtyInput.text().strip()

        if not name or not specialty:
            QMessageBox.warning(
                self,
                "Error",
                "Please fill in all fields for the doctor."
            )
            return

        self.db.add_doctor(name, specialty)

        self.load_data()

        self.doctorNameInput.clear()
        self.doctorSpecialtyInput.clear()

    def add_patient(self):
        name = self.patientNameInput.text().strip()
        age = self.patientAgeInput.text().strip()
        disease = self.patientDiseaseInput.text().strip()

        if not name or not age or not disease:
            QMessageBox.warning(
                self,
                "Error",
                "Please fill in all fields for the patient."
            )
            return

        try:
            age = int(age)
        except ValueError:
            QMessageBox.warning(
                self,
                "Error",
                "Age must be a number."
            )
            return

        self.db.add_patient(name, age, disease)

        self.load_data()

        self.patientNameInput.clear()
        self.patientAgeInput.clear()
        self.patientDiseaseInput.clear()

    def search_doctor(self):
        search_text = self.doctorSearchInput.text().strip()

        self.load_data(
            doctor_search=search_text
        )

    def search_patient(self):
        search_text = self.patientSearchInput.text().strip()

        self.load_data(
            patient_search=search_text
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = HospitalApp()
    window.show()

    sys.exit(app.exec_())