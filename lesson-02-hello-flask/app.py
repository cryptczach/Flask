from flask import Flask

# Create the Flask application instance
app = Flask(__name__)


# Route 1: Home page
@app.route('/')
def home():
    return '<h1>Hello, Flask!</h1><p>Welcome to my first web app.</p>'


# Route 2: About page
@app.route('/about')
def about():
    return '<h1>About</h1><p>This app was built with Flask and Python.</p>'


# -------------------------------------------------------
# EXERCISE 2.1: Add two more routes below
# 1. /contact  → show contact email
# 2. /team     → show an HTML list of 3 team member names
# -------------------------------------------------------


# -------------------------------------------------------
# EXERCISE 2.2: Dynamic route with a URL parameter
# Visit /greet/YourName to see a personalized greeting
# -------------------------------------------------------
@app.route('/greet/<name>')
def greet(name):
    return f'<h1>Hello, {name}!</h1><p>Welcome to Flask!</p>'


if __name__ == '__main__':
    # debug=True: auto-reloads on file save and shows detailed errors
    app.run(debug=True)
