# Lesson 6: REST APIs with Flask

## Objectives

- Understand what a REST API is
- Return JSON responses with `jsonify()`
- Build CRUD endpoints (Create, Read, Update, Delete)
- Call a Flask API from the frontend using JavaScript `fetch()`
- Understand request bodies with `request.get_json()`

---

## What is a REST API?

A **REST API** (Representational State Transfer) is a web service that:
- Communicates using **HTTP** (same as websites)
- Exchanges data as **JSON** (JavaScript Object Notation)
- Organizes everything around **resources** (e.g., `/employees`, `/products`)

### HTML page vs REST API

| | Web Page | REST API |
|--|---------|----------|
| Returns | HTML (for browsers) | JSON (for code) |
| Used by | Browsers | JavaScript, mobile apps, other servers |
| Response | Visual page | Data structure |

---

## JSON Basics

JSON is a text format for data. It maps directly to Python dictionaries and lists:

```python
# Python dict ↔ JSON object
{"name": "Maria", "salary": 45000}

# Python list ↔ JSON array
[{"id": 1}, {"id": 2}]
```

---

## `jsonify()` — Returning JSON from Flask

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/hello')
def hello():
    return jsonify({'message': 'Hello from the API!', 'status': 'ok'})
```

Visit `http://127.0.0.1:5000/api/hello`:
```json
{
  "message": "Hello from the API!",
  "status": "ok"
}
```

---

## Building a CRUD API

CRUD = **C**reate, **R**ead, **U**pdate, **D**elete

| Action | HTTP Method | URL | Description |
|--------|------------|-----|-------------|
| Create | POST | `/api/employees` | Add a new employee |
| Read All | GET | `/api/employees` | Get all employees |
| Read One | GET | `/api/employees/1` | Get employee by ID |
| Update | PUT | `/api/employees/1` | Update an employee |
| Delete | DELETE | `/api/employees/1` | Delete an employee |

This is the **standard REST convention** followed by most APIs worldwide.

---

## Reading JSON from the Request

When a frontend sends data as JSON (not a form), read it with `request.get_json()`:

```python
from flask import request

@app.route('/api/employees', methods=['POST'])
def create_employee():
    data = request.get_json()          # Parse JSON from request body
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    name = data.get('name')
    salary = data.get('salary')
    # ...process and save...
    return jsonify({'message': 'Created', 'name': name}), 201
```

---

## Calling the API from JavaScript (`fetch`)

The frontend sends requests to the API using the `fetch()` function:

```javascript
// GET request
async function loadEmployees() {
    const response = await fetch('/api/employees');
    const data = await response.json();       // Parse JSON response
    console.log(data);
}

// POST request — send JSON data
async function createEmployee(employee) {
    const response = await fetch('/api/employees', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(employee)        // Convert JS object to JSON string
    });
    const result = await response.json();
    console.log(result);
}
```

---

## CORS: Cross-Origin Requests

If your frontend is on a different domain than your API, you'll get a **CORS error**. For development, install `flask-cors`:

```bash
pip install flask-cors
```

```python
from flask_cors import CORS
app = Flask(__name__)
CORS(app)   # Allow all origins (development only)
```

---

## Exercises

### Exercise 6.1: Products API

Create an API with these endpoints:
- `GET /api/products` — returns list of 3 products (id, name, price)
- `GET /api/products/<id>` — returns a single product
- `POST /api/products` — adds a new product (reads JSON body)

### Exercise 6.2: Frontend + API

Create an `index.html` page with a button "Load Employees". When clicked, call `GET /api/employees` and display the results in a table on the page using JavaScript `fetch()`.

### Exercise 6.3: Error Handling

Update your API endpoints to return proper HTTP status codes:
- `404` when a resource is not found
- `400` when data is missing or invalid
- `201` when a resource is created successfully

---

## Summary

| Concept | Code |
|---------|------|
| Return JSON | `return jsonify({'key': 'value'})` |
| Read JSON body | `data = request.get_json()` |
| GET all | `@app.route('/api/items')` |
| GET one | `@app.route('/api/items/<int:id>')` |
| POST create | `@app.route('/api/items', methods=['POST'])` |
| 404 response | `return jsonify({'error': '...'}), 404` |
| JS fetch GET | `fetch('/api/items')` |
| JS fetch POST | `fetch('/url', {method:'POST', body: JSON.stringify(data)})` |

---

**Next:** [Lesson 7 - Employee Form Project →](../lesson-07-employee-form/README.md)
