# Lab 4: Payroll Computation

## Overview

**Difficulty:** Intermediate  
**Topics:** Business logic on the backend, numeric computation, tax brackets, formatted output  
**Estimated Time:** 45–60 minutes

---

## Learning Objectives

- Implement a multi-step payroll computation in Flask
- Apply Philippine income tax brackets (simplified)
- Compute deductions: SSS, PhilHealth, Pag-IBIG, withholding tax
- Return a detailed payslip breakdown as JSON
- Display a formatted payslip on screen

---

## Background: Philippine Monthly Payroll

A typical Philippine payslip includes:

**Gross Pay:** Base salary + allowances + overtime

**Mandatory Deductions:**
| Deduction | Rate | Cap / Notes |
|-----------|------|-------------|
| SSS | 4.5% of salary | Max ₱900/month |
| PhilHealth | 2.5% of salary | Shared with employer |
| Pag-IBIG (HDMF) | 2% of salary | Max ₱200/month |

**Withholding Tax:** Based on monthly taxable income (after mandatory deductions):

| Taxable Income (Monthly) | Tax |
|--------------------------|-----|
| ≤ ₱20,833 | 0% |
| ₱20,834 – ₱33,333 | 20% of excess over ₱20,833 |
| ₱33,334 – ₱66,667 | ₱2,500 + 25% of excess over ₱33,333 |
| ₱66,668 – ₱166,667 | ₱10,833 + 30% of excess over ₱66,667 |
| > ₱166,667 | ₱40,833 + 32% of excess over ₱166,667 |

**Net Pay = Gross Pay − Total Deductions**

---

## API Specification

### Endpoint: `POST /api/payroll`

**Request:**
```json
{
    "name": "Maria Santos",
    "basic_salary": 45000,
    "allowances": 3000,
    "overtime_hours": 8,
    "overtime_rate": 1.25
}
```

**Response (200):**
```json
{
    "name": "Maria Santos",
    "gross_pay": 50250.00,
    "deductions": {
        "sss": 900.00,
        "philhealth": 1125.00,
        "pagibig": 200.00,
        "withholding_tax": 5550.00,
        "total": 7775.00
    },
    "net_pay": 42475.00,
    "breakdown": {
        "basic_salary": 45000,
        "allowances": 3000,
        "overtime_pay": 2250.00,
        "taxable_income": 47325.00
    }
}
```

---

## Computation Steps

```
1. overtime_pay    = (basic_salary / 240) * overtime_hours * overtime_rate
   (240 = standard working hours per month: 8 hrs × 30 days)

2. gross_pay       = basic_salary + allowances + overtime_pay

3. sss             = min(basic_salary * 0.045, 900)
   philhealth      = basic_salary * 0.025
   pagibig         = min(basic_salary * 0.02, 200)

4. taxable_income  = gross_pay - sss - philhealth - pagibig

5. withholding_tax = based on taxable_income using the bracket table above

6. total_deductions = sss + philhealth + pagibig + withholding_tax

7. net_pay         = gross_pay - total_deductions
```

---

## Instructions

### Part 1 — Backend (starter/app.py)

1. Read the JSON body and extract all fields
2. Apply default values: `allowances=0`, `overtime_hours=0`, `overtime_rate=1.25`
3. Implement each computation step in order
4. Implement the `compute_withholding_tax()` helper function using the bracket table
5. Return the full payslip JSON

### Part 2 — Frontend (starter/templates/payroll.html)

1. Build a payroll form with the required fields
2. On submit, POST to `/api/payroll`
3. Display a formatted payslip card showing all amounts

---

## Hints

### Hint 1 — Overtime pay calculation
```python
hourly_rate  = basic_salary / 240
overtime_pay = hourly_rate * overtime_hours * overtime_rate
```

### Hint 2 — Withholding tax function
```python
def compute_withholding_tax(taxable_income):
    if taxable_income <= 20833:
        return 0
    elif taxable_income <= 33333:
        return (taxable_income - 20833) * 0.20
    elif taxable_income <= 66667:
        return 2500 + (taxable_income - 33333) * 0.25
    elif taxable_income <= 166667:
        return 10833 + (taxable_income - 66667) * 0.30
    else:
        return 40833 + (taxable_income - 166667) * 0.32
```

### Hint 3 — Rounding currency values
```python
round(value, 2)
```

### Hint 4 — Formatting in JavaScript
```javascript
const money = n => '₱' + n.toLocaleString('en-PH', {minimumFractionDigits: 2});
```

---

## Extension Challenges

1. Add a `13th_month_pay` field — compute it as `basic_salary / 12` and include it in results
2. Add a `night_differential` field — compute 10% of hourly rate per night hour
3. Support annual tax filing: add `GET /api/payroll/annual?salary=X&months=12`
4. Show a **comparison chart** of gross pay vs net pay vs deductions using CSS bars

---

## Checking Your Work

Run `solution/app.py` and try: basic_salary=45000, allowances=3000, overtime_hours=8
