# Lesson 1: Setup & Installation

## Objectives

- Install Python 3 on your machine
- Understand what a virtual environment is and why it matters
- Install Flask inside a virtual environment
- Verify everything is working

---

## Step 1: Check if Python is Installed

Open your **Terminal** (macOS/Linux) or **Command Prompt** (Windows) and run:

```bash
python3 --version
```

You should see something like `Python 3.10.x` or higher.

> **If Python is not installed:** Download it from https://www.python.org/downloads/  
> Choose Python 3.10 or newer. During installation on Windows, check **"Add Python to PATH"**.

---

## Step 2: Understand Virtual Environments

A **virtual environment** is an isolated Python workspace. It lets you install packages for one project without affecting other projects or your system Python.

Think of it like a clean desk dedicated to one task — tools on this desk don't interfere with other desks.

```
Your Computer
│
├── System Python (global)
├── Project A/
│   └── venv/   ← Flask 2.3, requests 2.28
└── Project B/
    └── venv/   ← Flask 3.0, numpy 1.25
```

---

## Step 3: Create a Project Folder

```bash
# Navigate to a good location (e.g., Desktop or Documents)
cd ~/Desktop

# Create a folder for this lesson
mkdir flask-lesson-01
cd flask-lesson-01
```

---

## Step 4: Create a Virtual Environment

```bash
# Create the virtual environment (named "venv")
python3 -m venv venv
```

This creates a `venv/` folder inside your project. **Never edit files inside `venv/` manually.**

---

## Step 5: Activate the Virtual Environment

**macOS / Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

When activated, your terminal prompt changes to show `(venv)` at the beginning:

```
(venv) your-computer:flask-lesson-01 $
```

> **Important:** You must activate the virtual environment every time you open a new terminal to work on this project.

---

## Step 6: Install Flask

With the virtual environment active, install Flask using `pip`:

```bash
pip install flask
```

You will see installation output. Flask and its dependencies will be downloaded.

To verify the installation:

```bash
python -c "import flask; print(flask.__version__)"
```

You should see a version number like `3.0.x`.

---

## Step 7: (Optional) Save Your Dependencies

It's good practice to save a list of installed packages:

```bash
pip freeze > requirements.txt
```

This creates a `requirements.txt` file. Others can reproduce your environment with:

```bash
pip install -r requirements.txt
```

---

## Step 8: Deactivate (When You're Done)

When you finish working on the project:

```bash
deactivate
```

Your prompt returns to normal. Flask is no longer active in this terminal.

---

## Summary

| Command | Purpose |
|---------|---------|
| `python3 -m venv venv` | Create virtual environment |
| `source venv/bin/activate` | Activate (macOS/Linux) |
| `venv\Scripts\activate` | Activate (Windows) |
| `pip install flask` | Install Flask |
| `pip freeze > requirements.txt` | Save dependencies |
| `deactivate` | Deactivate environment |

---

## Checkpoint: Self-Check Questions

1. Why do we use a virtual environment instead of installing Flask globally?
2. What does `pip` stand for, and what does it do?
3. How do you know when a virtual environment is active?
4. What file stores your project's dependencies?

---

## Troubleshooting Common Issues

| Problem | Solution |
|---------|---------|
| `python3: command not found` | Install Python from python.org |
| `pip: command not found` | Try `python3 -m pip install flask` |
| Permission errors | Never use `sudo pip install` — use a venv instead |
| `venv\Scripts\activate` not working (Windows) | Run `Set-ExecutionPolicy -Scope CurrentUser Unrestricted` in PowerShell first |

---

**Next:** [Lesson 2 - Hello Flask →](../lesson-02-hello-flask/README.md)
