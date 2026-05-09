# Employee Management REST API

## 📌 Overview
Developed a RESTful API using Flask and SQLite to manage employee records with CRUD operations.

## ⚙️ Tech Stack
- Python
- Flask
- SQLite
- SQLAlchemy
- Postman

## 🚀 Features
- Create Employee
- Get All Employees
- Get Employee By ID
- Update Employee
- Delete Employee

## 📂 Project Structure

employee-api/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
└── screenshots/

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run application

```bash
python app.py
```

### 3. API runs at

```text
http://127.0.0.1:5000
```

## 🧪 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /employees | Create employee |
| GET | /employees | Get all employees |
| GET | /employees/<id> | Get employee by ID |
| PUT | /employees/<id> | Update employee |
| DELETE | /employees/<id> | Delete employee |

## 📬 Tested Using
- Postman

## 📈 Learning Outcomes
- REST API Development
- CRUD Operations
- Database Integration
- Backend Development using Flask