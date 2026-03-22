# Flask Web Development Course
## Build an Employee Management System from Scratch

---

## Course Overview

This hands-on course teaches you how to build web applications using **Flask**, a lightweight Python web framework. By the end, you will have built a fully functional **Employee Form Web Page** that submits data to a backend API and processes it.

---

## Prerequisites

- Basic Python knowledge (variables, functions, lists, dictionaries)
- A computer with internet access
- No prior web development experience needed

---

## Learning Objectives

By completing this course, you will be able to:

1. Install and configure Flask in a Python virtual environment
2. Create routes and handle HTTP requests (GET, POST)
3. Render HTML templates using Jinja2
4. Build HTML forms and process form submissions
5. Create REST API endpoints that return JSON
6. Submit form data to a backend via an API
7. Apply Flask to real-world use cases

---

## Course Structure

```
FLASK/
├── README.md                    ← You are here
├── lesson-01-setup/             ← Installation & environment setup
├── lesson-02-hello-flask/       ← Your first Flask app
├── lesson-03-routes/            ← Routes and URL building
├── lesson-04-templates/         ← HTML templates with Jinja2
├── lesson-05-forms/             ← Forms and POST requests
├── lesson-06-rest-api/          ← Building REST APIs
├── lesson-07-employee-form/     ← Final project: Employee Form
├── lab-01-calculator/           ← Lab: Simple Calculator API
├── lab-02-bmi-calculator/       ← Lab: BMI Calculator
├── lab-03-employee-registration/← Lab: Employee Registration
├── lab-04-payroll/              ← Lab: Payroll Computation
└── lab-05-grade-tracker/        ← Lab: Student Grade Tracker
```

---

## Recommended Learning Path

| Step | Folder | Topic | Est. Time |
|------|--------|-------|-----------|
| 1 | `lesson-01-setup` | Install Python, Flask, virtual environment | 20 min |
| 2 | `lesson-02-hello-flask` | First Flask app, run the dev server | 20 min |
| 3 | `lesson-03-routes` | Routes, URL params, HTTP methods | 30 min |
| 4 | `lesson-04-templates` | Jinja2 templates, rendering HTML | 30 min |
| 5 | `lesson-05-forms` | HTML forms, POST requests | 30 min |
| 6 | `lesson-06-rest-api` | JSON APIs, `jsonify`, `fetch` | 40 min |
| 7 | `lesson-07-employee-form` | Full employee form project | 60 min |
| Lab 1 | `lab-01-calculator` | Calculator API exercise | 30 min |
| Lab 2 | `lab-02-bmi-calculator` | BMI Calculator exercise | 30 min |
| Lab 3 | `lab-03-employee-registration` | Employee Registration exercise | 45 min |
| Lab 4 | `lab-04-payroll` | Payroll computation exercise | 45 min |
| Lab 5 | `lab-05-grade-tracker` | Grade tracker exercise | 45 min |

---

## Quick Start

```bash
# 1. Open Terminal and navigate to any lesson folder
cd lesson-02-hello-flask

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate       # macOS/Linux
# venv\Scripts\activate          # Windows

# 3. Install Flask
pip install flask

# 4. Run the app
python app.py

# 5. Open browser to http://127.0.0.1:5000
```

---

## How Labs Work

Each lab folder contains:

```
lab-XX-name/
├── README.md       ← Instructions, objectives, hints
├── starter/        ← Incomplete code — YOUR starting point
│   ├── app.py
│   └── templates/
└── solution/       ← Complete working solution (check AFTER you try!)
    ├── app.py
    └── templates/
```

> **Rule:** Always try the `starter/` code first before looking at `solution/`.

---

## Tips for Success

- Type out the code yourself — don't just copy-paste
- Read error messages carefully; Flask has helpful debug messages
- Use `print()` to inspect data flowing through your backend
- Use browser DevTools (F12) → Network tab to inspect API calls
- Google is your friend — Flask has excellent official documentation

---

*Happy coding! Start with `lesson-01-setup/README.md`*
