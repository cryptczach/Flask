# Lab 1: Simple Calculator API

## Overview

**Difficulty:** Beginner  
**Topics:** Flask routes, `request.get_json()`, `jsonify()`, arithmetic, error handling  
**Estimated Time:** 30–40 minutes

---

## Learning Objectives

- Build a REST API endpoint that accepts two numbers and an operation
- Perform arithmetic (add, subtract, multiply, divide) on the backend
- Return a JSON response with the result
- Handle errors gracefully (division by zero, invalid operation)

---

## Background: Why process math on the backend?

You can do math in JavaScript on the frontend. But backend computation matters when:
- The formula is **complex or proprietary** and shouldn't be exposed to users
- The result needs to be **logged, audited, or stored**
- The calculation involves **sensitive data** (e.g., payroll, tax, prices)

This lab simulates a backend calculation service.

---

## API Specification

### Endpoint: `POST /api/calculate`

**Request Body (JSON):**
```json
{
    "num1": 10,
    "num2": 5,
    "operation": "add"
}
```

**Valid operations:** `add`, `subtract`, `multiply`, `divide`

**Success Response (200):**
```json
{
    "num1": 10,
    "num2": 5,
    "operation": "add",
    "result": 15,
    "expression": "10 + 5 = 15"
}
```

**Error — Division by Zero (400):**
```json
{
    "error": "Division by zero is not allowed."
}
```

**Error — Invalid Operation (400):**
```json
{
    "error": "Unknown operation: 'power'. Valid: add, subtract, multiply, divide"
}
```

**Error — Missing fields (400):**
```json
{
    "error": "Fields 'num1', 'num2', and 'operation' are required."
}
```

---

## Instructions

### Part 1 — Backend (app.py)

1. Open `starter/app.py`
2. Find the `TODO` comments
3. Implement the `calculate()` function:
   - Read `num1`, `num2`, `operation` from the JSON body
   - Validate that all three fields are present
   - Validate that `num1` and `num2` are numbers
   - Perform the requested operation
   - Handle division by zero
   - Return appropriate JSON responses

### Part 2 — Frontend (calculator.html)

1. Open `starter/templates/calculator.html`
2. Find the `TODO` comment in the `<script>` section
3. Implement the `calculate()` JavaScript function:
   - Read the values from the input fields
   - Send a `POST` request to `/api/calculate` with JSON body
   - Display the result (or error) on the page

---

## Guidance / Hints

### Hint 1 — Reading JSON in Flask
```python
data = request.get_json()
num1 = data.get('num1')
```

### Hint 2 — Checking if a value is a number
```python
if not isinstance(num1, (int, float)):
    return jsonify({'error': 'num1 must be a number'}), 400
```

### Hint 3 — The division by zero check
```python
if operation == 'divide' and num2 == 0:
    return jsonify({'error': 'Division by zero is not allowed.'}), 400
```

### Hint 4 — Using a dictionary to map operations
```python
operations = {
    'add':      lambda a, b: a + b,
    'subtract': lambda a, b: a - b,
    'multiply': lambda a, b: a * b,
    'divide':   lambda a, b: a / b,
}
if operation not in operations:
    return jsonify({'error': f'Unknown operation: {operation}'}), 400
result = operations[operation](num1, num2)
```

### Hint 5 — JavaScript fetch for POST
```javascript
const res  = await fetch('/api/calculate', {
    method:  'POST',
    headers: { 'Content-Type': 'application/json' },
    body:    JSON.stringify({ num1, num2, operation }),
});
const data = await res.json();
```

---

## Testing Your Solution

Once running, test with:

```bash
# Using curl (in a separate terminal)
curl -X POST http://127.0.0.1:5000/api/calculate \
     -H "Content-Type: application/json" \
     -d '{"num1": 10, "num2": 3, "operation": "divide"}'
```

Expected: `{"expression": "10.0 / 3.0 = 3.333...", "result": 3.333...}`

---

## Extension Challenges

1. Add a `modulo` operation (`%`)
2. Add a `power` operation (`**`)
3. Keep a history of the last 5 calculations and expose `GET /api/history`
4. Add a `GET /api/calculate?num1=10&num2=5&op=add` alternative using query strings

---

## Checking Your Work

Compare your solution with `solution/app.py` only after you've tried implementing it yourself.
