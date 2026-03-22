from flask import Flask, jsonify, request, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('calculator.html')


@app.route('/api/calculate', methods=['POST'])
def calculate():
    """
    TODO: Implement this function.

    Steps:
      1. Read the JSON body with request.get_json()
      2. Extract 'num1', 'num2', and 'operation' from the data
      3. Validate that all fields are present
      4. Validate that num1 and num2 are numbers (int or float)
      5. Check for division by zero BEFORE dividing
      6. Perform the calculation based on the operation string
      7. Return a JSON response with 'result' and 'expression'
      8. Return 400 with an 'error' message for invalid input

    Valid operations: 'add', 'subtract', 'multiply', 'divide'

    Example success response:
        {"num1": 10, "num2": 5, "operation": "add",
         "result": 15, "expression": "10 + 5 = 15"}
    """

    # STEP 1: Get the JSON body
    data = request.get_json()

    if not data:
        return jsonify({'error': 'Request body must be JSON.'}), 400

    # STEP 2: Extract values
    # TODO: Replace None with the correct code
    num1      = None   # hint: data.get('num1')
    num2      = None   # hint: data.get('num2')
    operation = None   # hint: data.get('operation')

    # STEP 3: Check for missing fields
    # TODO: Return 400 if any field is None/missing

    # STEP 4: Validate that num1 and num2 are numbers
    # TODO: Check isinstance(num1, (int, float))

    # STEP 5 & 6: Perform calculation
    # TODO: Handle each operation and division by zero

    # STEP 7: Return the result
    # TODO: return jsonify({...})

    return jsonify({'error': 'Not implemented yet'}), 501


if __name__ == '__main__':
    app.run(debug=True)
