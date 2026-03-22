from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# History of recent calculations
history = []

OPERATIONS = {
    'add':      ('+', lambda a, b: a + b),
    'subtract': ('−', lambda a, b: a - b),
    'multiply': ('×', lambda a, b: a * b),
    'divide':   ('÷', lambda a, b: a / b),
}


@app.route('/')
def index():
    return render_template('calculator.html')


@app.route('/api/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request body must be JSON.'}), 400

    num1      = data.get('num1')
    num2      = data.get('num2')
    operation = data.get('operation', '').lower()

    # ── Validate presence ──────────────────────────────────────────────────────
    if num1 is None or num2 is None or not operation:
        return jsonify({'error': "Fields 'num1', 'num2', and 'operation' are required."}), 400

    # ── Validate types ─────────────────────────────────────────────────────────
    if not isinstance(num1, (int, float)):
        return jsonify({'error': "'num1' must be a number."}), 400
    if not isinstance(num2, (int, float)):
        return jsonify({'error': "'num2' must be a number."}), 400

    # ── Validate operation ─────────────────────────────────────────────────────
    if operation not in OPERATIONS:
        valid = ', '.join(OPERATIONS.keys())
        return jsonify({'error': f"Unknown operation '{operation}'. Valid: {valid}"}), 400

    # ── Division by zero ───────────────────────────────────────────────────────
    if operation == 'divide' and num2 == 0:
        return jsonify({'error': 'Division by zero is not allowed.'}), 400

    # ── Compute ────────────────────────────────────────────────────────────────
    symbol, fn = OPERATIONS[operation]
    result     = fn(num1, num2)
    # Round to avoid floating point noise (e.g., 0.30000000000000004)
    result     = round(result, 10)

    expression = f'{num1} {symbol} {num2} = {result}'

    # Keep last 5 in history
    history.insert(0, {'expression': expression, 'result': result})
    if len(history) > 5:
        history.pop()

    return jsonify({
        'num1':       num1,
        'num2':       num2,
        'operation':  operation,
        'result':     result,
        'expression': expression,
    })


@app.route('/api/history', methods=['GET'])
def get_history():
    return jsonify({'history': history})


if __name__ == '__main__':
    app.run(debug=True)
