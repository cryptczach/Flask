from flask import Flask, render_template

app = Flask(__name__)

# Sample data — in real apps this comes from a database
employees = [
    {'id': 1, 'name': 'Maria Santos',  'department': 'Engineering', 'salary': 60000},
    {'id': 2, 'name': 'Jose Reyes',    'department': 'HR',          'salary': 45000},
    {'id': 3, 'name': 'Ana Cruz',      'department': 'Finance',     'salary': 52000},
    {'id': 4, 'name': 'Carlos Dizon',  'department': 'Engineering', 'salary': 70000},
    {'id': 5, 'name': 'Luisa Bautista','department': 'Marketing',   'salary': 40000},
]


@app.route('/')
def home():
    # Pass the total employee count to the template
    return render_template('index.html', total=len(employees))


@app.route('/employees')
def employee_list():
    # Pass the full employee list to the template
    return render_template('employees.html', employees=employees)


@app.route('/profile/<int:emp_id>')
def profile(emp_id):
    # Find the employee with the matching ID
    employee = next((e for e in employees if e['id'] == emp_id), None)
    if employee is None:
        return '<h2>Employee not found</h2>', 404
    return render_template('profile.html', employee=employee)


if __name__ == '__main__':
    app.run(debug=True)
