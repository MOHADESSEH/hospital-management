# hospital-management
# 🏥 Hospital Management System

A desktop-based **Hospital Management System** developed with **Python, PyQt5, SQLite, and Qt Designer**.

The application provides a simple and user-friendly interface for managing **doctors and patients**, including adding records, viewing stored data, and searching through the database.

---

## ✨ Features

### 👨‍⚕️ Doctor Management

* ➕ Add new doctors
* 🏷️ Store doctor name and medical specialty
* 🔎 Search doctors by name or specialty
* 📋 Display doctor records in a structured table

### 🧑‍⚕️ Patient Management

* ➕ Add new patients
* 👤 Store patient name
* 🎂 Store patient age
* 🩺 Store patient disease/condition
* 🔎 Search patients by name or disease
* 📋 Display patient records in a structured table

### 🗄️ Database

* Uses **SQLite** for local data storage
* Automatically creates the required database tables
* Uses parameterized SQL queries for database operations
* No external database server is required

### 🎨 User Interface

* Built with **PyQt5**
* UI designed using **Qt Designer / `.ui`**
* Custom application styling
* Interactive buttons and search fields
* Table-based data presentation

---

## 🛠️ Technologies Used

| Technology      | Purpose                    |
| --------------- | -------------------------- |
| 🐍 Python       | Application development    |
| 🖥️ PyQt5       | Desktop GUI                |
| 🎨 Qt Designer  | User interface design      |
| 🗄️ SQLite      | Local database             |
| 🔍 SQL          | Data storage and retrieval |
| 📦 Git & GitHub | Version control            |

---

## 📂 Project Structure

```text
hospital-management/
│
├── 📄 hospital_app.py       # Main application and database logic
├── 🎨 hospital.ui           # Qt Designer user interface
├── 📄 requirements.txt      # Python dependencies
├── 🚫 .gitignore             # Git ignored files
└── 🗄️ hospital.db           # Generated locally when the application runs
```

> **Note:** `hospital.db` is generated automatically by the application and should not be committed to the repository.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/MOHADESSEH/hospital-management.git
```

### 2. Navigate to the project directory

```bash
cd hospital-management
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the application with:

```bash
python hospital_app.py
```

The application window will open and automatically initialize the SQLite database.

---

## 🗃️ Database Design

The application currently uses two main tables:

### Doctors

```text
doctors
├── id
├── name
└── specialty
```

### Patients

```text
patients
├── id
├── name
├── age
└── disease
```

The database is created automatically using SQLite when the application starts.

---

## 🔍 Search Functionality

The system supports simple database search functionality.

### Doctor Search

Users can search by:

* Doctor name
* Medical specialty

### Patient Search

Users can search by:

* Patient name
* Disease/condition

Search operations use SQL `LIKE` queries to provide partial-text matching.

---

## 🧠 Application Architecture

The project follows a simple separation between the **user interface**, **application logic**, and **database operations**:

```text
┌──────────────────────────────┐
│       PyQt5 User Interface   │
│        hospital.ui           │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│       HospitalApp            │
│   Application Logic          │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│          Database            │
│      SQLite / SQL            │
└──────────────────────────────┘
```

---

## 🚀 Future Improvements

The project can be extended with additional hospital-management capabilities, including:

* 📅 Appointment management
* 👩‍⚕️ Staff management
* 💊 Prescription management
* 🏨 Department management
* 🧾 Billing and payment records
* 📊 Hospital statistics and dashboards
* 🔐 User authentication and role-based access
* ✏️ Edit and delete records
* 📤 Data export to CSV/Excel
* 🔎 Advanced filtering and sorting
* 📈 Data visualization and reporting

---

## 🎯 Learning Objectives

This project was developed as a practical exercise in:

* Python desktop application development
* Object-oriented programming
* GUI development with PyQt5
* SQLite database integration
* SQL queries and CRUD operations
* Qt Designer UI development
* Git and GitHub workflow
* Software project organization

---

## 📌 Project Status

🟢 **Current Status:** Functional prototype

The current version provides basic doctor and patient management with local SQLite storage and search functionality.

---

## 👩‍💻 Author

**Mohadesseh Ramesh**

Interested in:

* 🐍 Python Development
* 📊 Data Science
* 🤖 Artificial Intelligence
* 🔎 Information Retrieval
* 🧠 Knowledge Graphs & Semantic Web
* ⛏️ Data Mining
* 📚 Scientometrics

---

## ⭐ Acknowledgment

This project is part of my ongoing journey in **Python development, data science, and intelligent information systems**.

If you find this project useful or interesting, feel free to ⭐ **star the repository**.

---

## 📄 License

This project is available for educational and personal learning purposes.
