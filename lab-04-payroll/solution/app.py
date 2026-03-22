from flask import Flask, request, jsonify, render_template

app = Flask(__name__)


# ─────────────────────────────────────────────
# Helper: Withholding Tax Computation
# ─────────────────────────────────────────────

def compute_withholding_tax(taxable_income):
    """Compute monthly withholding tax using simplified BIR brackets."""
    if taxable_income <= 20833:
        return 0.0
    elif taxable_income <= 33333:
        return (taxable_income - 20833) * 0.20
    elif taxable_income <= 66667:
        return 2500 + (taxable_income - 33333) * 0.25
    elif taxable_income <= 166667:
        return 10833 + (taxable_income - 66667) * 0.30
    else:
        return 40833 + (taxable_income - 166667) * 0.32


# ─────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('payroll.html')


@app.route('/api/payroll', methods=['POST'])
def compute_payroll():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No data provided'}), 400

    # Step 1: Extract and validate fields
    name = data.get('name', '').strip()
    if not name:
        return jsonify({'error': 'Employee name is required'}), 400

    basic_salary = data.get('basic_salary')
    if basic_salary is None or not isinstance(basic_salary, (int, float)) or basic_salary <= 0:
        return jsonify({'error': 'basic_salary must be a positive number'}), 400

    allowances     = float(data.get('allowances', 0))
    overtime_hours = float(data.get('overtime_hours', 0))
    overtime_rate  = float(data.get('overtime_rate', 1.25))
    basic_salary   = float(basic_salary)

    # Step 2: Overtime pay
    # Monthly hours = 240 (8 hrs/day × 30 days)
    hourly_rate  = basic_salary / 240
    overtime_pay = hourly_rate * overtime_hours * overtime_rate

    # Step 3: Gross pay
    gross_pay = basic_salary + allowances + overtime_pay

    # Step 4: Mandatory government deductions
    sss        = min(basic_salary * 0.045, 900.0)
    philhealth = basic_salary * 0.025
    pagibig    = min(basic_salary * 0.02, 200.0)

    # Step 5: Taxable income (gross minus pre-tax deductions)
    taxable_income = gross_pay - sss - philhealth - pagibig

    # Step 6: Withholding tax
    withholding_tax = compute_withholding_tax(taxable_income)

    # Step 7: Totals
    total_deductions = sss + philhealth + pagibig + withholding_tax
    net_pay = gross_pay - total_deductions

    return jsonify({
        'name': name,
        'gross_pay': round(gross_pay, 2),
        'deductions': {
            'sss':             round(sss, 2),
            'philhealth':      round(philhealth, 2),
            'pagibig':         round(pagibig, 2),
            'withholding_tax': round(withholding_tax, 2),
            'total':           round(total_deductions, 2),
        },
        'net_pay': round(net_pay, 2),
        'breakdown': {
            'basic_salary':   round(basic_salary, 2),
            'allowances':     round(allowances, 2),
            'overtime_pay':   round(overtime_pay, 2),
            'taxable_income': round(taxable_income, 2),
        },
    })


if __name__ == '__main__':
    app.run(debug=True)
