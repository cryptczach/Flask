# Lesson 7: Final Project — Employee Form Web Application

## Objectives

- Build a complete, production-style employee management app
- Connect an HTML form to a Flask REST API using JavaScript `fetch()`
- Display submitted employees in a live table without page reload
- Apply all concepts from Lessons 1–6

---

## Project Overview

You will build a single-page application where:

1. A user fills out an **Employee Registration Form** (name, email, department, salary, hire date)
2. Clicking "Submit" sends the data to a **Flask REST API** via `fetch()`
3. The API validates and stores the data, returning a JSON response
4. The UI shows a **success message** and updates the **employees table** live

```
┌─────────────────────────────────────────┐
│          Employee Registration           │
│                                         │
│  Name:       [________________]          │
│  Email:      [________________]          │
│  Department: [HR ▼]                      │
│  Salary:     [________________]          │
│  Hire Date:  [________________]          │
│                                         │
│          [Register Employee]             │
└─────────────────────────────────────────┘
         │
         │ POST /api/employees
         │ { "name": ..., "salary": ... }
         ▼
┌─────────────────────────────────────────┐
│         Flask Backend (app.py)           │
│  1. Receive JSON via request.get_json()  │
│  2. Validate fields                      │
│  3. Store in employee list               │
│  4. Return JSON response                 │
└─────────────────────────────────────────┘
         │
         │ { "message": "Created", "employee": {...} }
         ▼
┌─────────────────────────────────────────┐
│     Frontend updates the table live      │
│  ID │ Name        │ Dept │ Salary       │
│  1  │ Maria S.    │ HR   │ ₱45,000      │
└─────────────────────────────────────────┘
```

---

## Project Structure

```
lesson-07-employee-form/
├── app.py
└── templates/
    └── index.html      ← Form + live table in one page
```

---

## How to Run

```bash
cd lesson-07-employee-form
python3 -m venv venv
source venv/bin/activate
pip install flask
python app.py
```

Open `http://127.0.0.1:5000`

---

## Key Design Decisions

### Why `fetch()` instead of a normal form submit?

A regular `<form method="POST">` causes a **full page reload**. Using `fetch()`:
- The page stays open
- We can show the result without reloading
- The employee table updates immediately

### Why separate the API (`/api/...`) from the page (`/`)?

This is called a **frontend/backend separation**:
- `GET /` — serves the HTML page (one time)
- `POST /api/employees` — handles data (called by JavaScript)

This pattern scales well — the same API can be consumed by a mobile app or another frontend later.

---

## Challenge Extensions

Once the base app is working, try adding:

1. **Search / Filter** — Add a search box that filters the employee table by name or department
2. **Delete Button** — Add a "Delete" button per row that calls `DELETE /api/employees/<id>`
3. **Edit Modal** — Click an employee row to open a pre-filled edit form
4. **Salary Statistics** — Show average, min, and max salary below the table
5. **Export to CSV** — Add a button to download the employee list as a `.csv` file via `GET /api/employees/export`

---

**This is the culmination of all 7 lessons!**  
Move on to the Lab Activities to practice with new real-world scenarios.
