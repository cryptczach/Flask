# Lesson 5: HTML Forms and POST Requests

## Objectives

- Build HTML forms that submit data to Flask
- Read submitted form data with `request.form`
- Handle GET (show form) and POST (process form) in the same route
- Validate inputs and show error messages
- Use `redirect` after POST to prevent duplicate submissions

---

## How Forms Work

When a user fills out a form and clicks Submit:

```
Browser                          Flask
  │                                │
  │── POST /submit ───────────────→│
  │    Body: name=John&dept=HR     │
  │                                │ (reads request.form)
  │ ←─── Response ─────────────────│
```

The form data is sent in the **request body** (not the URL).

---

## HTML Form Basics

```html
<form method="POST" action="/submit">
    <label>Name:</label>
    <input type="text" name="employee_name" required>

    <label>Department:</label>
    <select name="department">
        <option value="HR">Human Resources</option>
        <option value="Engineering">Engineering</option>
    </select>

    <button type="submit">Submit</button>
</form>
```

Key attributes:
- `method="POST"` — sends data in the request body
- `action="/submit"` — the URL to send data to
- `name="..."` — the key used to retrieve the value in Flask

---

## Reading Form Data in Flask

```python
from flask import request

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form.get('employee_name')   # reads the 'name' field
        dept = request.form.get('department')
        return f'Submitted: {name} from {dept}'
    # GET: show the empty form
    return render_template('form.html')
```

### `request.form` vs `request.form.get()`

```python
# Direct access — raises KeyError if field is missing
name = request.form['employee_name']

# .get() — returns None (or default) if field is missing (SAFER)
name = request.form.get('employee_name', '')
```

---

## The POST/Redirect/GET Pattern

**Problem:** If a user submits a form and then refreshes the page, the browser re-submits the form. This causes duplicate data.

**Solution:** After processing a POST, **redirect** to a GET request.

```python
from flask import redirect, url_for

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form.get('name')
        # Process data...
        return redirect(url_for('success'))   # Redirect after POST ✅
    return render_template('form.html')

@app.route('/success')
def success():
    return render_template('result.html')
```

---

## Input Validation

Always validate form data before using it:

```python
@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        name   = request.form.get('name', '').strip()
        salary = request.form.get('salary', '')

        # Validate
        if not name:
            error = 'Name is required.'
        elif not salary.isdigit():
            error = 'Salary must be a number.'
        else:
            salary = int(salary)
            # All good — process the data
            return redirect(url_for('success'))

    return render_template('form.html', error=error)
```

In the template:
```html
{% if error %}
    <div class="error">{{ error }}</div>
{% endif %}
```

---

## Exercises

### Exercise 5.1: Simple Contact Form

Create a form with fields:
- Name (text)
- Email (email)
- Message (textarea)

After submission, display a "Thank you, {name}! We received your message." page.

### Exercise 5.2: Validated Employee Form

Create an employee registration form with:
- Employee Name (required)
- Department (select: HR, Engineering, Finance, Marketing)
- Salary (number, must be > 0)

Show an error message if any field is invalid. On success, display the submitted data in a summary card.

### Exercise 5.3: Form with File Input (Challenge)

Add a "Profile Photo" field to the employee form using `<input type="file">`. Save the uploaded file to a folder called `uploads/` using Flask's `request.files`.

---

## Summary

| Concept | Code |
|---------|------|
| HTML form POST | `<form method="POST" action="/url">` |
| Read field | `request.form.get('field_name')` |
| Check method | `if request.method == 'POST':` |
| Validate | Check for empty, type, range |
| Redirect after POST | `return redirect(url_for('next_page'))` |

---

**Next:** [Lesson 6 - REST API with Flask →](../lesson-06-rest-api/README.md)
