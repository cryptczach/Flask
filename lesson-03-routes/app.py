from flask import Flask, request, redirect, url_for

app = Flask(__name__)


# ── Basic Routes ─────────────────────────────────────────

@app.route('/')
def home():
    # url_for() generates the URL for the 'about' function
    about_url = url_for('about')
    return f'<h1>Home</h1><a href="{about_url}">Go to About</a>'


@app.route('/about')
def about():
    home_url = url_for('home')
    return f'<h1>About Page</h1><a href="{home_url}">Back to Home</a>'


# ── URL Parameters ────────────────────────────────────────

@app.route('/employee/<int:emp_id>')
def get_employee(emp_id):
    """
    URL parameter: /employee/42
    <int:emp_id> captures an integer from the URL path.
    """
    return f'<h2>Employee ID: {emp_id}</h2>'


@app.route('/department/<dept>/employee/<int:emp_id>')
def dept_employee(dept, emp_id):
    """Multiple URL parameters: /department/HR/employee/7"""
    return f'<h2>Department: {dept.upper()} | Employee ID: {emp_id}</h2>'


# ── Query Strings ─────────────────────────────────────────

@app.route('/search')
def search():
    """
    Query string: /search?name=John&dept=HR
    request.args is a dict-like object with query parameters.
    """
    name = request.args.get('name', '')       # '' is the default
    dept = request.args.get('dept', 'All')
    return f'<h2>Search Results</h2><p>Name: {name} | Dept: {dept}</p>'


# ── HTTP Methods (GET + POST) ─────────────────────────────

@app.route('/ping', methods=['GET', 'POST'])
def ping():
    """Responds differently based on HTTP method."""
    if request.method == 'POST':
        return 'pong (POST)'
    return 'pong (GET)'


# ── Redirect Example ──────────────────────────────────────

@app.route('/old-home')
def old_home():
    """Redirecting from an old URL to the new home page."""
    return redirect(url_for('home'))


# ────────────────────────────────────────────────────────
# EXERCISE 3.1: Add /profile/<username> route
# EXERCISE 3.2: Add /search route with ?q= and ?limit= params
# EXERCISE 3.3: Modify /ping or add a new route that handles GET and POST
# ────────────────────────────────────────────────────────


if __name__ == '__main__':
    app.run(debug=True)
