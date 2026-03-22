from flask import Flask, request, jsonify, render_template

app = Flask(__name__)


# ─────────────────────────────────────────────
# Helper: Withholding Tax Computation
# ─────────────────────────────────────────────

def compute_withholding_tax(taxable_income):
    """
    TODO: Implement the withholding tax based on these brackets:

    Taxable Income (Monthly)       Tax
    ─────────────────────────────────────────────────────────
    ≤ ₱20,833                      0%
    ₱20,834 – ₱33,333              20% of excess over ₱20,833
    ₱33,334 – ₱66,667              ₱2,500 + 25% of excess over ₱33,333
    ₱66,668 – ₱166,667             ₱10,833 + 30% of excess over ₱66,667
    > ₱166,667                     ₱40,833 + 32% of excess over ₱166,667

    Return the computed withholding tax as a float.
    """
    pass  # TODO: Replace with your implementation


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

    # TODO Step 1: Extract fields from `data`
    # Required: name, basic_salary
    # Optional (with defaults): allowances=0, overtime_hours=0, overtime_rate=1.25
    name = None           # TODO: get 'name' from data  (required — return 400 if missing)
    basic_salary = None   # TODO: get 'basic_salary' from data  (required — return 400 if missing or not a positive number)
    allowances = None     # TODO: get 'allowances', default 0
    overtime_hours = None # TODO: get 'overtime_hours', default 0
    overtime_rate = None  # TODO: get 'overtime_rate', default 1.25

    # TODO Step 2: Compute overtime pay
    # Formula: (basic_salary / 240) * overtime_hours * overtime_rate
    overtime_pay = None  # TODO

    # TODO Step 3: Compute gross pay
    # gross_pay = basic_salary + allowances + overtime_pay
    gross_pay = None  # TODO

    # TODO Step 4: Compute mandatory deductions
    # sss      = min(basic_salary * 0.045, 900)
    # philhealth = basic_salary * 0.025
    # pagibig  = min(basic_salary * 0.02, 200)
    sss = None        # TODO
    philhealth = None # TODO
    pagibig = None    # TODO

    # TODO Step 5: Compute taxable income
    # taxable_income = gross_pay - sss - philhealth - pagibig
    taxable_income = None  # TODO

    # TODO Step 6: Compute withholding tax using the helper above
    withholding_tax = None  # TODO: call compute_withholding_tax(taxable_income)

    # TODO Step 7: Compute total deductions and net pay
    # total_deductions = sss + philhealth + pagibig + withholding_tax
    # net_pay = gross_pay - total_deductions
    total_deductions = None  # TODO
    net_pay = None           # TODO

    # TODO Step 8: Build and return the response
    # Return a JSON object with:
    # - name
    # - gross_pay
    # - deductions: { sss, philhealth, pagibig, withholding_tax, total }
    # - net_pay
    # - breakdown: { basic_salary, allowances, overtime_pay, taxable_income }
    # Round all monetary values to 2 decimal places using round(value, 2)
    return jsonify({'error': 'Not implemented yet'}), 501  # TODO: replace with actual response


if __name__ == '__main__':
    app.run(debug=True)
