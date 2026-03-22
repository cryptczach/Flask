# Lab 2: BMI Calculator

## Overview

**Difficulty:** Beginner  
**Topics:** POST API, data validation, numeric computation, classification logic  
**Estimated Time:** 30–40 minutes

---

## Learning Objectives

- Accept height and weight from a form/API and compute BMI
- Classify the BMI into health categories
- Return structured JSON with the result, category, and health advice
- Validate that inputs are positive numbers

---

## Background: What is BMI?

**Body Mass Index (BMI)** is a simple index used to classify underweight, normal, overweight, and obese adults. It is calculated as:

$$BMI = \frac{weight\ (kg)}{height\ (m)^2}$$

| BMI Range | Category |
|-----------|---------|
| < 18.5 | Underweight |
| 18.5 – 24.9 | Normal weight |
| 25.0 – 29.9 | Overweight |
| ≥ 30.0 | Obese |

In this lab, you will build a Flask API that accepts weight and height, computes the BMI, and returns the category and a brief health message.

---

## API Specification

### Endpoint: `POST /api/bmi`

**Request Body (JSON):**
```json
{
    "weight_kg": 70,
    "height_cm": 175
}
```

**Success Response (200):**
```json
{
    "weight_kg": 70,
    "height_cm": 175,
    "height_m": 1.75,
    "bmi": 22.86,
    "category": "Normal weight",
    "advice": "You have a healthy weight. Keep it up!"
}
```

**Error — Negative/zero value (400):**
```json
{
    "error": "weight_kg must be a positive number."
}
```

---

## Instructions

### Part 1 — Backend (app.py)

Open `starter/app.py` and complete the `calculate_bmi()` function:

1. Extract `weight_kg` and `height_cm` from the JSON body
2. Validate both values are present and positive numbers
3. Convert `height_cm` to meters: `height_m = height_cm / 100`
4. Calculate BMI: `bmi = weight_kg / (height_m ** 2)`
5. Round BMI to 2 decimal places
6. Determine the category and advice message using if/elif/else
7. Return the full response JSON

### Part 2 — Frontend (bmi.html)

Open `starter/templates/bmi.html` and complete the JavaScript:

1. Read weight and height from the input fields
2. Send a `POST` request to `/api/bmi`
3. Display the BMI value, category, and advice
4. Color-code the category (green = normal, yellow = overweight, red = obese, blue = underweight)

---

## Guidance / Hints

### Hint 1 — The BMI Formula in Python
```python
height_m = height_cm / 100
bmi      = weight_kg / (height_m ** 2)
bmi      = round(bmi, 2)
```

### Hint 2 — Classification Logic
```python
if bmi < 18.5:
    category = 'Underweight'
    advice   = 'Consider consulting a nutritionist to gain healthy weight.'
elif bmi < 25.0:
    category = 'Normal weight'
    advice   = 'You have a healthy weight. Keep it up!'
elif bmi < 30.0:
    category = 'Overweight'
    advice   = 'Consider more physical activity and a balanced diet.'
else:
    category = 'Obese'
    advice   = 'Please consult a healthcare provider for guidance.'
```

### Hint 3 — Validation
```python
if not isinstance(weight_kg, (int, float)) or weight_kg <= 0:
    return jsonify({'error': 'weight_kg must be a positive number.'}), 400
```

### Hint 4 — Color coding in JS
```javascript
const colors = {
    'Underweight': '#3498db',
    'Normal weight': '#2ecc71',
    'Overweight': '#f39c12',
    'Obese': '#e74c3c',
};
```

---

## Extension Challenges

1. Support **imperial units** — add an `units` field (`'metric'` or `'imperial'`). If imperial, convert pounds → kg and inches → cm before computing.
2. Add a **BMI chart** that visually marks where the user falls on a scale from 10 to 40.
3. Calculate **Ideal Body Weight (IBW)** using the Devine formula and include it in the response.
4. Add a `GET /api/bmi/table` endpoint that returns the full classification table as JSON.

---

## Checking Your Work

Run the solution with `python solution/app.py` and compare your output.
