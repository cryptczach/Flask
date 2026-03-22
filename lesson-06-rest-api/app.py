from flask import Flask, jsonify, request

app = Flask(__name__)

# ── In-memory "database" ──────────────────────────────────────────────────────
# In a real application you would use a database (SQLite, PostgreSQL, etc.)
_next_id = 1
employees = []


def find_employee(emp_id: int):
    """Helper: return employee dict by id, or None."""
    return next((e for e in employees if e['id'] == emp_id), None)


# ── READ ALL — GET /api/employees ─────────────────────────────────────────────
@app.route('/api/employees', methods=['GET'])
def get_employees():
    """Return the full list of employees as JSON."""
    return jsonify({
        'count': len(employees),
        'employees': employees
    })


# ── READ ONE — GET /api/employees/<id> ────────────────────────────────────────
@app.route('/api/employees/<int:emp_id>', methods=['GET'])
def get_employee(emp_id):
    """Return a single employee by ID."""
    employee = find_employee(emp_id)
    if employee is None:
        return jsonify({'error': f'Employee {emp_id} not found'}), 404
    return jsonify(employee)


# ── CREATE — POST /api/employees ─────────────────────────────────────────────
@app.route('/api/employees', methods=['POST'])
def create_employee():
    """
    Accepts JSON body:
      { "name": "...", "department": "...", "salary": 45000 }
    Returns the created employee with a generated ID.
    """
    global _next_id
    data = request.get_json()

    if not data:
        return jsonify({'error': 'Request body must be JSON'}), 400

    name       = data.get('name', '').strip()
    department = data.get('department', '').strip()
    salary     = data.get('salary')

    # ── Validate ──────────────────────────────────────────────────────────────
    errors = {}
    if not name:
        errors['name'] = 'Name is required'
    if not department:
        errors['department'] = 'Department is required'
    if salary is None:
        errors['salary'] = 'Salary is required'
    elif not isinstance(salary, (int, float)) or salary <= 0:
        errors['salary'] = 'Salary must be a positive number'

    if errors:
        return jsonify({'errors': errors}), 400

    new_employee = {
        'id':         _next_id,
        'name':       name,
        'department': department,
        'salary':     salary,
    }
    employees.append(new_employee)
    _next_id += 1

    return jsonify({'message': 'Employee created', 'employee': new_employee}), 201


# ── UPDATE — PUT /api/employees/<id> ─────────────────────────────────────────
@app.route('/api/employees/<int:emp_id>', methods=['PUT'])
def update_employee(emp_id):
    """Update one or more fields of an existing employee."""
    employee = find_employee(emp_id)
    if employee is None:
        return jsonify({'error': f'Employee {emp_id} not found'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request body must be JSON'}), 400

    # Only update provided fields
    if 'name' in data:
        employee['name'] = data['name'].strip()
    if 'department' in data:
        employee['department'] = data['department'].strip()
    if 'salary' in data:
        employee['salary'] = data['salary']

    return jsonify({'message': 'Employee updated', 'employee': employee})


# ── DELETE — DELETE /api/employees/<id> ──────────────────────────────────────
@app.route('/api/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    """Remove an employee from the list."""
    employee = find_employee(emp_id)
    if employee is None:
        return jsonify({'error': f'Employee {emp_id} not found'}), 404

    employees.remove(employee)
    return jsonify({'message': f'Employee {emp_id} deleted successfully'})


# ── Frontend page — GET / ─────────────────────────────────────────────────────
@app.route('/')
def index():
    """Serve the API demo frontend."""
    from flask import render_template
    return render_template('index.html')


if __name__ == '__main__':
    # Seed with some sample data
    employees.extend([
        {'id': 1, 'name': 'Maria Santos',   'department': 'Engineering', 'salary': 60000},
        {'id': 2, 'name': 'Jose Reyes',     'department': 'HR',          'salary': 45000},
        {'id': 3, 'name': 'Ana Cruz',       'department': 'Finance',     'salary': 52000},
    ])
    _next_id = 4
    app.run(debug=True)
