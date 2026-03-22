from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory list to store submitted employees (resets when server restarts)
submitted_employees = []


@app.route('/', methods=['GET', 'POST'])
def employee_form():
    """
    GET:  Show the empty employee registration form.
    POST: Validate and process the submitted data.
    """
    errors = {}

    if request.method == 'POST':
        # ── Read form data ──────────────────────────────────────────
        name       = request.form.get('name', '').strip()
        department = request.form.get('department', '').strip()
        salary_str = request.form.get('salary', '').strip()
        email      = request.form.get('email', '').strip()

        # ── Validate inputs ─────────────────────────────────────────
        if not name:
            errors['name'] = 'Employee name is required.'

        if not department:
            errors['department'] = 'Please select a department.'

        if not salary_str:
            errors['salary'] = 'Salary is required.'
        else:
            try:
                salary = float(salary_str)
                if salary <= 0:
                    errors['salary'] = 'Salary must be greater than zero.'
            except ValueError:
                errors['salary'] = 'Salary must be a valid number.'

        if not email or '@' not in email:
            errors['email'] = 'A valid email address is required.'

        # ── Process if no errors ────────────────────────────────────
        if not errors:
            new_employee = {
                'id':         len(submitted_employees) + 1,
                'name':       name,
                'department': department,
                'salary':     float(salary_str),
                'email':      email,
            }
            submitted_employees.append(new_employee)
            # POST → Redirect → GET prevents duplicate submissions on refresh
            return redirect(url_for('success', emp_id=new_employee['id']))

        # Re-render form with errors and previously entered values
        form_data = {'name': name, 'department': department,
                     'salary': salary_str, 'email': email}
        return render_template('form.html', errors=errors, form_data=form_data)

    # GET: render empty form
    return render_template('form.html', errors={}, form_data={})


@app.route('/success/<int:emp_id>')
def success(emp_id):
    """Show a success page after a valid form submission."""
    employee = next((e for e in submitted_employees if e['id'] == emp_id), None)
    if employee is None:
        return redirect(url_for('employee_form'))
    return render_template('result.html', employee=employee)


@app.route('/all')
def all_employees():
    """Display all submitted employees."""
    return render_template('all.html', employees=submitted_employees)


if __name__ == '__main__':
    app.run(debug=True)
