from flask import Flask, jsonify, request, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('bmi.html')


@app.route('/api/bmi', methods=['POST'])
def calculate_bmi():
    """
    TODO: Implement BMI calculation.

    Steps:
      1. Get JSON body with request.get_json()
      2. Extract 'weight_kg' and 'height_cm'
      3. Validate: both must be present and positive numbers
      4. Convert height: height_m = height_cm / 100
      5. Calculate: bmi = weight_kg / (height_m ** 2), rounded to 2 decimals
      6. Classify into: Underweight / Normal weight / Overweight / Obese
      7. Return JSON with: weight_kg, height_cm, height_m, bmi, category, advice

    BMI Ranges:
      < 18.5         → Underweight
      18.5 to 24.9   → Normal weight
      25.0 to 29.9   → Overweight
      >= 30.0        → Obese
    """

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request body must be JSON.'}), 400

    # TODO: Extract weight_kg and height_cm from data
    weight_kg = None
    height_cm = None

    # TODO: Validate weight_kg (must be a positive number)

    # TODO: Validate height_cm (must be a positive number)

    # TODO: Convert height to meters

    # TODO: Calculate BMI

    # TODO: Classify BMI and set advice message

    # TODO: Return JSON response

    return jsonify({'error': 'Not implemented yet'}), 501


if __name__ == '__main__':
    app.run(debug=True)
