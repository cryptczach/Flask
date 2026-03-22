# Lesson 2: Hello Flask — Your First Web App

## Objectives

- Understand the structure of a Flask application
- Create and run your first Flask route
- Understand what happens when you visit a URL
- Use Flask's development server

---

## What is Flask?

Flask is a **micro web framework** for Python. "Micro" means it gives you the essentials without forcing you into a specific structure.

Flask handles:
- Receiving HTTP requests (GET, POST, etc.)
- Routing requests to the right Python function
- Returning responses (HTML, JSON, redirects)

---

## Key Concepts

### The Request-Response Cycle

```
Browser                    Flask Server
  │                             │
  │── GET /hello ─────────────→ │
  │                             │ (runs your Python function)
  │ ←────────── "Hello World!" ─│
  │                             │
```

Every time you visit a URL, your browser sends an HTTP **request**. Flask processes it and sends back a **response**.

### Routes

A **route** connects a URL path to a Python function. When Flask receives a request for that URL, it calls the function and returns its result.

```python
@app.route('/hello')      # URL path
def say_hello():          # Python function
    return "Hello!"       # Response sent to browser
```

---

## Your First Flask App

### Step 1: Create the project

```bash
mkdir flask-lesson-02
cd flask-lesson-02
python3 -m venv venv
source venv/bin/activate    # macOS/Linux
pip install flask
```

### Step 2: Create `app.py`

Create a file called `app.py` with the following content (see `app.py` in this folder):

```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Hello, Flask!</h1><p>Welcome to my first web app.</p>'

@app.route('/about')
def about():
    return '<h1>About</h1><p>This app was built with Flask.</p>'

if __name__ == '__main__':
    app.run(debug=True)
```

### Step 3: Run the App

```bash
python app.py
```

You should see:

```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Open your browser and visit:
- `http://127.0.0.1:5000/` → Home page
- `http://127.0.0.1:5000/about` → About page

---

## Code Breakdown

```python
from flask import Flask          # Import the Flask class
```
We import the Flask class from the `flask` package.

```python
app = Flask(__name__)            # Create a Flask application instance
```
`__name__` tells Flask where to find templates and static files. For now, just know this line is required.

```python
@app.route('/')                  # Decorator: maps URL '/' to this function
def home():
    return '<h1>Hello, Flask!</h1>'  # Return HTML string as response
```

The `@app.route()` decorator registers the function as a route handler.

```python
if __name__ == '__main__':
    app.run(debug=True)          # Start the development server
```

`debug=True` enables:
- **Auto-reload**: Flask restarts when you save changes
- **Debug error pages**: Detailed error info in the browser

> **Warning:** Never use `debug=True` in production. It's for development only.

---

## Exercise 2.1: Add More Pages

Open `app.py` and add two new routes:

1. A `/contact` route that returns: `<h1>Contact</h1><p>Email: hello@company.com</p>`
2. A `/team` route that returns an HTML list of 3 team member names

**Expected result:** Visiting `http://127.0.0.1:5000/contact` shows the contact page.

---

## Exercise 2.2: Dynamic Content

Flask can use variables in URLs. Add this route to your app:

```python
@app.route('/greet/<name>')
def greet(name):
    return f'<h1>Hello, {name}!</h1>'
```

Now visit:
- `http://127.0.0.1:5000/greet/Maria`
- `http://127.0.0.1:5000/greet/Juan`

**What happens? Why?**

---

## HTTP Status Codes

Flask returns status code `200 OK` by default. You can return custom status codes:

```python
@app.route('/not-found')
def not_found():
    return '<h1>Page Not Found</h1>', 404
```

Common status codes:
| Code | Meaning |
|------|---------|
| 200 | OK — Success |
| 201 | Created — Resource was created |
| 400 | Bad Request — Invalid input |
| 404 | Not Found — URL doesn't exist |
| 500 | Internal Server Error |

---

## Summary

| Concept | What It Does |
|---------|-------------|
| `Flask(__name__)` | Creates the app |
| `@app.route('/path')` | Registers a URL route |
| `return 'text'` | Sends a response |
| `app.run(debug=True)` | Starts dev server |
| `<variable>` in route | Captures URL parameters |

---

**Next:** [Lesson 3 - Routes and URL Building →](../lesson-03-routes/README.md)
