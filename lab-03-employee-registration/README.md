# Lab 3: Employee Registration Form

## Overview

**Difficulty:** Intermediate  
**Topics:** Full-stack form, API design, data storage, list rendering, field validation  
**Estimated Time:** 45–60 minutes

---

## Learning Objectives

- Build a complete employee registration form connected to a Flask API
- Store submitted data in a server-side list
- Retrieve and display all employees via a `GET` endpoint
- Validate multiple fields and return structured error responses
- Update the UI dynamically without page reload (using `fetch`)

---

## Background

You are building the HR portal for a company. The HR manager needs a page to:
1. Register new employees (name, email, department, position, salary, start date)
2. View all registered employees in a table
3. Search employees by name or department

This mirrors a real-world HR system, but uses in-memory storage instead of a database.

---

## API Specification

### `POST /api/employees`

Register a new employee.

**Request body:**
```json
{
    "name": "Maria Santos",
    "email": "maria@company.com",
    "department": "Engineering",
    "position": "Junior Developer",
    "salary": 45000,
    "start_date": "2026-03-01"
}
```

**Success (201):**
```json
{
    "message": "Employee registered.",
    "employee": {
        "id": 1,
        "name": "Maria Santos",
        "email": "maria@company.com",
        "department": "Engineering",
        "position": "Junior Developer",
        "salary": 45000,
        "start_date": "2026-03-01"
    }
}
```

**Validation Error (400):**
```json
{
    "errors": {
        "email": "Email address is required.",
        "salary": "Salary must be greater than zero."
    }
}
```

### `GET /api/employees`

Returns all employees (optionally filtered by `?department=HR`).

### `DELETE /api/employees/<id>`

Removes an employee by ID.

---

## Instructions

### Part 1 — Backend (starter/app.py)

Complete the following TODOs:

1. **`POST /api/employees`** — validate and store a new employee
2. **`GET /api/employees`** — return full list (support optional `?department=` filter)
3. **`DELETE /api/employees/<id>`** — remove by ID

### Part 2 — Frontend (starter/templates/employee.html)

Complete the JavaScript TODOs:

1. **Form submit** → send POST to `/api/employees`, show validation errors inline
2. **Load employees** → GET all employees on page load and when a new one is created
3. **Delete button** → send DELETE request, remove row from table

---

## Field Validation Requirements

| Field | Rules |
|-------|-------|
| name | Required, min 2 characters |
| email | Required, must contain `@` |
| department | Required, must be one of: HR, Engineering, Finance, Marketing, Operations |
| position | Required, min 2 characters |
| salary | Required, must be a positive number |
| start_date | Required |

---

## Guidance / Hints

### Hint 1 — Storing employees in a list
```python
employees = []  # Global list
_next_id  = 1

def register(data):
    global _next_id
    employee = {'id': _next_id, **data}
    employees.append(employee)
    _next_id += 1
    return employee
```

### Hint 2 — Filtering by department in GET
```python
dept   = request.args.get('department')
result = [e for e in employees if e['department'] == dept] if dept else employees
```

### Hint 3 — Showing inline errors in the form
```javascript
if (data.errors) {
    Object.entries(data.errors).forEach(([field, msg]) => {
        const el = document.getElementById('err-' + field);
        if (el) el.textContent = msg;
    });
}
```

### Hint 4 — Building a table row from employee data
```javascript
const row = `<tr>
    <td>${emp.id}</td>
    <td>${emp.name}</td>
    <td>${emp.department}</td>
    <td>₱${emp.salary.toLocaleString()}</td>
    <td><button onclick="deleteEmp(${emp.id})">Delete</button></td>
</tr>`;
```

---

## Extension Challenges

1. Add an **"Edit" button** per row that opens a pre-filled form to update salary or position
2. Add a **search bar** that filters the table by name or email in real-time
3. Track `created_at` timestamp (use Python's `datetime.now().isoformat()`) and display it
4. Add a `GET /api/employees/export` endpoint that returns a plain-text CSV of all employees

---

## Checking Your Work

Run `solution/app.py` to see the expected behavior.
