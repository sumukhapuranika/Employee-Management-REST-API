from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from database import db

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employees.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Employee Model
class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    department = db.Column(db.String(100))
    salary = db.Column(db.Float)

# Create database
with app.app_context():
    db.create_all()

# Home Route
@app.route('/')
def home():
    return {"message": "Employee Management API Running"}

# CREATE Employee
@app.route('/employees', methods=['POST'])
def create_employee():
    data = request.get_json()

    employee = Employee(
        name=data['name'],
        department=data['department'],
        salary=data['salary']
    )

    db.session.add(employee)
    db.session.commit()

    return jsonify({"message": "Employee created successfully"}), 201

# GET All Employees
@app.route('/employees', methods=['GET'])
def get_employees():
    employees = Employee.query.all()

    result = []

    for emp in employees:
        result.append({
            "id": emp.id,
            "name": emp.name,
            "department": emp.department,
            "salary": emp.salary
        })

    return jsonify(result)

# GET Employee By ID
@app.route('/employees/<int:id>', methods=['GET'])
def get_employee(id):
    emp = Employee.query.get_or_404(id)

    return jsonify({
        "id": emp.id,
        "name": emp.name,
        "department": emp.department,
        "salary": emp.salary
    })

# UPDATE Employee
@app.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    emp = Employee.query.get_or_404(id)

    data = request.get_json()

    emp.name = data['name']
    emp.department = data['department']
    emp.salary = data['salary']

    db.session.commit()

    return jsonify({"message": "Employee updated successfully"})

# DELETE Employee
@app.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    emp = Employee.query.get_or_404(id)

    db.session.delete(emp)
    db.session.commit()

    return jsonify({"message": "Employee deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)