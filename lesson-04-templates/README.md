# Lesson 4: HTML Templates with Jinja2

## Objectives

- Understand why templates are better than inline HTML strings
- Use `render_template()` to serve HTML files
- Use Jinja2 syntax: variables, conditionals, loops
- Create a base template with template inheritance

---

## Why Templates?

In lessons 2 and 3, we returned raw HTML strings from our Python functions. This becomes messy quickly:

```python
# Ugly and hard to maintain ❌
def home():
    html = '<html><head><title>Home</title></head><body>'
    html += '<h1>Welcome</h1>'
    html += '<p>This is a long page with lots of content...</p>'
    html += '</body></html>'
    return html
```

Flask solves this with **templates**: separate `.html` files that your Python functions render.

```python
# Clean and maintainable ✅
def home():
    return render_template('index.html', title='Home')
```

---

## Project Structure

Flask looks for templates in a folder named `templates/` inside your project:

```
lesson-04-templates/
├── app.py
└── templates/
    ├── base.html        ← Shared layout
    ├── index.html       ← Home page
    └── profile.html     ← Profile page
```

---

## `render_template()`

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/profile/<name>')
def profile(name):
    # Pass variables to the template as keyword arguments
    return render_template('profile.html', employee_name=name, role='Developer')
```

---

## Jinja2 Template Syntax

Jinja2 is Flask's templating engine. It lets you embed Python-like logic inside HTML.

### 1. Variables

Wrap variable names in `{{ }}` to output their values:

```html
<h1>Hello, {{ employee_name }}!</h1>
<p>Your role is: {{ role }}</p>
```

### 2. Conditionals

```html
{% if salary > 50000 %}
    <p class="high">High earner</p>
{% elif salary > 30000 %}
    <p class="medium">Mid-range</p>
{% else %}
    <p class="entry">Entry level</p>
{% endif %}
```

### 3. Loops

```html
<ul>
{% for employee in employees %}
    <li>{{ employee.name }} — {{ employee.department }}</li>
{% endfor %}
</ul>
```

### 4. Filters

Jinja2 has built-in filters to format output:

```html
{{ name | upper }}          → JOHN DOE
{{ name | lower }}          → john doe
{{ salary | round(2) }}     → 45000.50
{{ items | length }}        → 5
{{ text | truncate(50) }}   → This is a long text that will be...
```

---

## Template Inheritance

Instead of repeating the same `<head>`, navigation, and footer in every page, create a **base template** and **extend** it:

### `templates/base.html`
```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My App{% endblock %}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; }
        nav { background: #333; color: white; padding: 10px; }
        nav a { color: white; margin-right: 15px; text-decoration: none; }
        main { padding: 20px; }
    </style>
</head>
<body>
    <nav>
        <a href="/">Home</a>
        <a href="/employees">Employees</a>
    </nav>
    <main>
        {% block content %}{% endblock %}
    </main>
</body>
</html>
```

### `templates/index.html`
```html
{% extends "base.html" %}

{% block title %}Home — Employee Portal{% endblock %}

{% block content %}
<h1>Welcome to the Employee Portal</h1>
<p>Total employees: {{ total }}</p>
{% endblock %}
```

The child template **fills in the blocks** defined by the parent. Everything outside the blocks is inherited automatically.

---

## Exercises

### Exercise 4.1: Employee List Page

In `templates/employees.html`, display a list of employees passed from `app.py`.

**In `app.py`:**
```python
employees = [
    {'name': 'Maria Santos', 'dept': 'Engineering'},
    {'name': 'Jose Reyes',   'dept': 'HR'},
    {'name': 'Ana Cruz',     'dept': 'Finance'},
]

@app.route('/employees')
def employees():
    return render_template('employees.html', employees=employees)
```

**In `templates/employees.html`:** Display all employees in an HTML table.

### Exercise 4.2: Conditional Greeting

Pass a `time_of_day` variable (`'morning'`, `'afternoon'`, `'evening'`) and display:
- "Good morning!" if `time_of_day == 'morning'`
- "Good afternoon!" if afternoon
- "Good evening!" otherwise

---

## Summary

| Concept | Syntax |
|---------|--------|
| Output variable | `{{ variable }}` |
| Conditional | `{% if %}...{% elif %}...{% else %}...{% endif %}` |
| Loop | `{% for item in list %}...{% endfor %}` |
| Filter | `{{ value \| filter_name }}` |
| Extend base | `{% extends "base.html" %}` |
| Fill block | `{% block name %}...{% endblock %}` |
| Render template | `render_template('page.html', var=value)` |

---

**Next:** [Lesson 5 - Forms and POST Requests →](../lesson-05-forms/README.md)
