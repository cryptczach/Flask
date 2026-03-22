from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

VALID_DEPARTMENTS = ['HR', 'Engineering', 'Finance', 'Marketing', 'Operations']

employees = []
_next_id  = 1


@app.route('/')
def index():
    return render_template('employee.html')


# ── TODO 1: GET /api/employees ────────────────────────────────────────────────
@app.route('/api/employees', methods=['GET'])
def get_employees():
    """
    TODO: Return all employees as JSON.
    Support optional ?department=<name> query parameter to filter results.

    Response format:
        { "count": N, "employees": [...] }
    """
    # TODO: implement filtering by department query param
    # TODO: return jsonify(...)
    return jsonify({'error': 'Not implemented yet'}), 501


# ── TODO 2: POST /api/employees ───────────────────────────────────────────────
@app.route('/api/employees', methods=['POST'])
def create_employee():
    """
    TODO: Register a new employee.

    Required fields: name, email, department, position, salary, start_date
    Validation rules:
      - name:       required, min 2 chars
      - email:      required, must contain '@'
      - department: must be in VALID_DEPARTMENTS
      - position:   required, min 2 chars
      - salary:     required, must be a positive number
      - start_date: required

    On success → 201 with employee data
    On error   → 400 with errors dict
    """
    global _next_id
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request body must be JSON.'}), 400

    # TODO: Extract fields from data

    # TODO: Validate each field and collect errors into a dict

    # TODO: If there are errors, return 400

    # TODO: Create the employee dict and append to employees list

    # TODO: Return 201 with the new employee
    return jsonify({'error': 'Not implemented yet'}), 501


# ── TODO 3: DELETE /api/employees/<id> ───────────────────────────────────────
@app.route('/api/employees/<int:emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    """
    TODO: Remove employee with the given ID.
    Return 404 if not found.
    """
    # TODO: Find employee by id
    # TODO: Remove from list
    # TODO: Return success message
    return jsonify({'error': 'Not implemented yet'}), 501


if __name__ == '__main__':
    app.run(debug=True)
