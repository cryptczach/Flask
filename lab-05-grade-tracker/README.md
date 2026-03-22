# Lab 5: Student Grade Tracker

## Overview

**Difficulty:** Intermediate  
**Topics:** List processing, average computation, letter grades, GPA, JSON API, dynamic table rendering  
**Estimated Time:** 45–60 minutes

---

## Learning Objectives

- Accept a list of subject scores as JSON input
- Compute average, letter grade, GPA equivalent, and pass/fail status
- Return a detailed results object from a Flask API endpoint
- Render a color-coded grade table on the frontend using JavaScript

---

## Background: Grading Criteria

### Letter Grade Scale

| Average Score | Letter Grade | GPA Equivalent | Status |
|---------------|--------------|----------------|--------|
| 97 – 100      | A+           | 4.0            | Pass   |
| 93 – 96       | A            | 4.0            | Pass   |
| 90 – 92       | A−           | 3.7            | Pass   |
| 87 – 89       | B+           | 3.3            | Pass   |
| 83 – 86       | B            | 3.0            | Pass   |
| 80 – 82       | B−           | 2.7            | Pass   |
| 77 – 79       | C+           | 2.3            | Pass   |
| 73 – 76       | C            | 2.0            | Pass   |
| 70 – 72       | C−           | 1.7            | Pass   |
| 67 – 69       | D+           | 1.3            | Pass   |
| 65 – 66       | D            | 1.0            | Pass   |
| < 65          | F            | 0.0            | Fail   |

### Subject Grading (per subject)

Each subject score is also individually graded using the same scale. A subject is flagged as **failed** if the score < 65.

---

## API Specification

### Endpoint: `POST /api/grades`

**Request:**
```json
{
    "student_name": "Juan dela Cruz",
    "subjects": [
        {"name": "Mathematics", "score": 88},
        {"name": "English",     "score": 92},
        {"name": "Science",     "score": 75},
        {"name": "Filipino",    "score": 61},
        {"name": "History",     "score": 83}
    ]
}
```

**Response (200):**
```json
{
    "student_name": "Juan dela Cruz",
    "average": 79.8,
    "letter_grade": "C+",
    "gpa": 2.3,
    "status": "Pass",
    "failed_subjects": ["Filipino"],
    "subject_results": [
        {"name": "Mathematics", "score": 88, "grade": "B+", "gpa": 3.3, "passed": true},
        {"name": "English",     "score": 92, "grade": "A−", "gpa": 3.7, "passed": true},
        {"name": "Science",     "score": 75, "grade": "C",  "gpa": 2.0, "passed": true},
        {"name": "Filipino",    "score": 61, "grade": "F",  "gpa": 0.0, "passed": false},
        {"name": "History",     "score": 83, "grade": "B",  "gpa": 3.0, "passed": true}
    ],
    "highest_subject": {"name": "English", "score": 92},
    "lowest_subject":  {"name": "Filipino", "score": 61}
}
```

---

## Computation Steps

```
1. Validate: student_name must be present; subjects must be a non-empty list (max 20)
   Each subject must have a non-empty name and a score between 0 and 100 (inclusive)

2. For each subject:
   a. Look up the letter grade and GPA from the scale table
   b. Determine passed = (score >= 65)

3. Compute overall average: sum(scores) / len(scores)  → round to 2 decimal places

4. Look up the overall letter grade and GPA using the same scale

5. Collect failed_subjects — names of subjects where passed is False

6. Compute status:
   status = "Pass" if average >= 65 else "Fail"

7. Find highest_subject (max score) and lowest_subject (min score)
```

---

## Instructions

### Part 1 — Backend (starter/app.py)

1. Build the `score_to_grade()` helper that returns `(letter, gpa, passed)` for a given score
2. Implement `POST /api/grades` with full validation and the computation steps above
3. Return the response object as described in the API spec

### Part 2 — Frontend (starter/templates/grades.html)

1. Build a form to collect the student name and up to 6 subject entries (name + score)
2. On submit, POST to `/api/grades`
3. Display the result:
   - Summary card (name, average, letter grade, GPA, status)
   - Subject table with color-coded rows (green = pass, red = fail)
   - Highlight highest and lowest subjects

---

## Hints

### Hint 1 — Grade lookup with a list of thresholds
```python
GRADE_SCALE = [
    (97, 'A+', 4.0),
    (93, 'A',  4.0),
    (90, 'A-', 3.7),
    (87, 'B+', 3.3),
    (83, 'B',  3.0),
    (80, 'B-', 2.7),
    (77, 'C+', 2.3),
    (73, 'C',  2.0),
    (70, 'C-', 1.7),
    (67, 'D+', 1.3),
    (65, 'D',  1.0),
]

def score_to_grade(score):
    for min_score, letter, gpa in GRADE_SCALE:
        if score >= min_score:
            return letter, gpa, True
    return 'F', 0.0, False
```

### Hint 2 — Averaging scores from a list of dicts
```python
scores = [s['score'] for s in subjects]
average = sum(scores) / len(scores)
```

### Hint 3 — Highest and lowest
```python
highest = max(subject_results, key=lambda s: s['score'])
lowest  = min(subject_results, key=lambda s: s['score'])
```

### Hint 4 — Color-coding rows in JavaScript
```javascript
row.style.background = subject.passed ? 'rgba(34,197,94,.12)' : 'rgba(239,68,68,.12)';
```

---

## Extension Challenges

1. Add a `GET /api/grades/history` endpoint that stores the last 10 grade submissions in memory
2. Show a bar chart of subject scores using CSS `width` percentages
3. Add a **rank** column — rank subjects from highest to lowest score
4. Add weighted scoring: each subject can carry a `weight` (e.g., `1.0` or `2.0`); compute weighted average

---

## Checking Your Work

Run `solution/app.py` and use this test input:
- Name: `Juan dela Cruz`
- Mathematics: 88, English: 92, Science: 75, Filipino: 61, History: 83
- Expected average: **79.80**, grade: **C+**, GPA: **2.3**, status: **Pass**
