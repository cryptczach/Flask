from flask import Flask, jsonify, request, render_template
from datetime import datetime

app = Flask(__name__)

VALID_DEPARTMENTS = ['HR', 'Engineering', 'Finance', 'Marketing', 'Operations']

employees = []
_next_id  = 1


@app.route('/')
def index():
    return render_template('employee.html')


@app.route('/api/employees', methods=['GET'])
def get_employees():
    dept   = request.args.get('department')
    result = [e for e in employees if e['department'] == dept] if dept else employees
    return jsonify({'count': len(result), 'employees': result})


@app.route('/api/employees', methods=['POST'])
def create_employee():
    global _next_id
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request body must be JSON.'}), 400

    name       = str(data.get('name',       '')).strip()
    email      = str(data.get('email',      '')).strip()
    department = str(data.get('department', '')).strip()
    position   = str(data.get('position',   '')).strip()
    start_date = str(data.get('start_date', '')).strip()
    salary_raw = data.get('salary')

    errors = {}

    if len(name) < 2:
        errors['name'] = 'Name must be at least 2 characters.'

    if not email or '@' not in email:
        errors['email'] = 'A valid email address is required.'
    elif any(e['email'] == email for e in employees):
        errors['email'] = 'This email is already registered.'

    if department not in VALID_DEPARTMENTS:
        errors['department'] = f'Must be one of: {", ".join(VALID_DEPARTMENTS)}'

    if len(position) < 2:
        errors['position'] = 'Position must be at least 2 characters.'

    if not start_date:
        errors['start_date'] = 'Start date is required.'

    if salary_raw is None:
        errors['salary'] = 'Salary is required.'
    else:
        try:
            salary = float(salary_raw)
            if salary <= 0:
                errors['salary'] = 'Salary must be greater than zero.'
        except (TypeError, ValueError):
            errors['salary'] = 'Salary must be a valid number.'

    if errors:
        return jsonify({'errors': errors}), 400

    new_emp = {
        'id':         _next_id,
        'name':       name,
        'email':      email,
        'department': department,
        'position':   position,
        'salary':     float(salary_raw),
        'start_date': start_date,
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M'),
    }
    employees.append(new_emp)
    _next_id += 1

    return jsonify({'message': 'Employee registered.', 'employee': new_emp}), 201


@app.route('/api/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    emp = next((e for e in employees if e['id'] == emp_id), None)
    if emp is None:
        return jsonify({'error': f'Employee {emp_id} not found.'}), 404
    employees.remove(emp)
    return jsonify({'message': f'Employee {emp_id} deleted.'})


if __name__ == '__main__':
    app.run(debug=True)
