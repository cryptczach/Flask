from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# ── In-memory storage ─────────────────────────────────────────────────────────
_next_id  = 1
employees = []

VALID_DEPARTMENTS = ['HR', 'Engineering', 'Finance', 'Marketing', 'Operations']


# ── Frontend page ─────────────────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')


# ── API: GET all employees ────────────────────────────────────────────────────
@app.route('/api/employees', methods=['GET'])
def get_employees():
    dept   = request.args.get('department')
    result = [e for e in employees if e['department'] == dept] if dept else employees
    return jsonify({'count': len(result), 'employees': result})


# ── API: GET one employee ─────────────────────────────────────────────────────
@app.route('/api/employees/<int:emp_id>', methods=['GET'])
def get_employee(emp_id):
    emp = next((e for e in employees if e['id'] == emp_id), None)
    if emp is None:
        return jsonify({'error': f'Employee {emp_id} not found'}), 404
    return jsonify(emp)


# ── API: CREATE employee ──────────────────────────────────────────────────────
@app.route('/api/employees', methods=['POST'])
def create_employee():
    global _next_id
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Expected JSON body'}), 400

    name       = str(data.get('name',       '')).strip()
    email      = str(data.get('email',      '')).strip()
    department = str(data.get('department', '')).strip()
    hire_date  = str(data.get('hire_date',  '')).strip()
    salary_raw = data.get('salary')

    # ── Validate ──────────────────────────────────────────────────────────────
    errors = {}
    if not name:
        errors['name'] = 'Full name is required.'
    if not email or '@' not in email:
        errors['email'] = 'A valid email address is required.'
    if department not in VALID_DEPARTMENTS:
        errors['department'] = f'Department must be one of: {", ".join(VALID_DEPARTMENTS)}'
    if not hire_date:
        errors['hire_date'] = 'Hire date is required.'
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
        'salary':     float(salary_raw),
        'hire_date':  hire_date,
    }
    employees.append(new_emp)
    _next_id += 1

    return jsonify({'message': 'Employee registered successfully.', 'employee': new_emp}), 201


# ── API: DELETE employee ──────────────────────────────────────────────────────
@app.route('/api/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    emp = next((e for e in employees if e['id'] == emp_id), None)
    if emp is None:
        return jsonify({'error': f'Employee {emp_id} not found'}), 404
    employees.remove(emp)
    return jsonify({'message': f'Employee {emp_id} deleted.'})


# ── API: Salary statistics ────────────────────────────────────────────────────
@app.route('/api/employees/stats', methods=['GET'])
def salary_stats():
    if not employees:
        return jsonify({'message': 'No employees yet.', 'stats': None})
    salaries = [e['salary'] for e in employees]
    return jsonify({
        'count':   len(salaries),
        'average': round(sum(salaries) / len(salaries), 2),
        'minimum': min(salaries),
        'maximum': max(salaries),
        'total':   sum(salaries),
    })


if __name__ == '__main__':
    app.run(debug=True)
