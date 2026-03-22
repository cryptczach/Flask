# Lesson 3: Routes and URL Building

## Objectives

- Handle different HTTP methods (GET, POST)
- Use URL parameters and query strings
- Use `url_for()` to build URLs programmatically
- Return different types of responses

---

## HTTP Methods: GET vs POST

Every HTTP request has a **method** that describes the intent:

| Method | Purpose | Data Location |
|--------|---------|---------------|
| GET | Retrieve/read data | URL (visible) |
| POST | Submit/send data | Request body (hidden) |
| PUT | Update existing data | Request body |
| DELETE | Delete data | URL or body |

By default, Flask routes only respond to **GET** requests. You must explicitly allow other methods:

```python
@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        return 'Data received via POST'
    return 'Send me some data via POST'
```

---

## URL Parameters (Path Variables)

URL parameters are parts of the URL path that vary:

```python
# Single variable
@app.route('/employee/<int:emp_id>')
def get_employee(emp_id):
    return f'Employee ID: {emp_id}'

# Multiple variables
@app.route('/department/<dept>/employee/<int:emp_id>')
def dept_employee(dept, emp_id):
    return f'Dept: {dept}, Employee: {emp_id}'
```

### Type Converters

| Converter | Example | Description |
|-----------|---------|-------------|
| `<name>` | `/user/john` | String (default) |
| `<int:id>` | `/item/42` | Integer |
| `<float:price>` | `/price/9.99` | Float |

---

## Query Strings

Query strings appear after `?` in a URL: `/search?name=John&dept=HR`

```python
from flask import request

@app.route('/search')
def search():
    name = request.args.get('name', '')      # Default: empty string
    dept = request.args.get('dept', 'All')  # Default: 'All'
    return f'Searching for: {name} in {dept}'
```

Visit: `http://127.0.0.1:5000/search?name=John&dept=HR`

---

## `url_for()` — Building URLs

Instead of hardcoding URLs as strings, use `url_for()` to generate them from function names. This is safer and handles changes automatically.

```python
from flask import url_for, redirect

@app.route('/')
def home():
    return '<a href="/about">About</a>'      # Hardcoded — fragile

@app.route('/safe-home')
def safe_home():
    # Better: use url_for
    about_url = url_for('about')             # '/about'
    return f'<a href="{about_url}">About</a>'

@app.route('/about')
def about():
    return 'About page'
```

### Redirecting

```python
from flask import redirect, url_for

@app.route('/old-page')
def old_page():
    return redirect(url_for('home'))         # Redirect to home function
```

---

## The `request` Object

When Flask receives a request, it provides all request data through the `request` object:

```python
from flask import request

@app.route('/info')
def info():
    method  = request.method         # 'GET', 'POST', etc.
    path    = request.path           # '/info'
    args    = request.args           # Query string parameters (dict)
    form    = request.form           # POST form data (dict)
    json    = request.get_json()     # JSON body (for API calls)
    headers = request.headers        # HTTP headers
    return f'Method: {method}, Path: {path}'
```

---

## Exercises

### Exercise 3.1: Profile Route

Add a route `/profile/<username>` that returns:
```html
<h2>Profile: john_doe</h2><p>Role: Employee</p>
```
Replace `john_doe` with the actual `username` from the URL.

### Exercise 3.2: Search with Query String

Add a route `/search` that reads two query parameters:
- `q` — search term
- `limit` — max results (default: 10)

Return: `Searching for: "<term>", max results: <limit>`

Test with: `http://127.0.0.1:5000/search?q=python&limit=5`

### Exercise 3.3: Method Check

Add a route `/ping` that:
- Returns `"pong (GET)"` for GET requests
- Returns `"pong (POST)"` for POST requests

Use `request.method` to distinguish.

---

## Summary

| Feature | Syntax | Example |
|---------|--------|---------|
| URL param | `<name>` | `/user/<name>` |
| Typed param | `<int:id>` | `/item/<int:id>` |
| Query string | `request.args.get('key')` | `?search=flask` |
| HTTP method | `methods=['GET','POST']` | `@app.route('/x', methods=...)` |
| Build URL | `url_for('function_name')` | `url_for('home')` → `/` |
| Redirect | `redirect(url)` | `redirect(url_for('home'))` |

---

**Next:** [Lesson 4 - Templates with Jinja2 →](../lesson-04-templates/README.md)
