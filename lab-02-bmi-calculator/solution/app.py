from flask import Flask, jsonify, request, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('bmi.html')


@app.route('/api/bmi', methods=['POST'])
def calculate_bmi():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Request body must be JSON.'}), 400

    weight_kg = data.get('weight_kg')
    height_cm = data.get('height_cm')

    # ── Validation ─────────────────────────────────────────────────────────────
    if weight_kg is None:
        return jsonify({'error': "'weight_kg' is required."}), 400
    if not isinstance(weight_kg, (int, float)) or weight_kg <= 0:
        return jsonify({'error': "'weight_kg' must be a positive number."}), 400

    if height_cm is None:
        return jsonify({'error': "'height_cm' is required."}), 400
    if not isinstance(height_cm, (int, float)) or height_cm <= 0:
        return jsonify({'error': "'height_cm' must be a positive number."}), 400

    # ── Computation ────────────────────────────────────────────────────────────
    height_m = height_cm / 100
    bmi      = round(weight_kg / (height_m ** 2), 2)

    # ── Classification ─────────────────────────────────────────────────────────
    if bmi < 18.5:
        category = 'Underweight'
        advice   = 'Consider consulting a nutritionist to gain healthy weight.'
    elif bmi < 25.0:
        category = 'Normal weight'
        advice   = 'You have a healthy weight. Keep up the good work!'
    elif bmi < 30.0:
        category = 'Overweight'
        advice   = 'Consider more physical activity and a balanced diet.'
    else:
        category = 'Obese'
        advice   = 'Please consult a healthcare provider for personalized guidance.'

    return jsonify({
        'weight_kg': weight_kg,
        'height_cm': height_cm,
        'height_m':  round(height_m, 4),
        'bmi':       bmi,
        'category':  category,
        'advice':    advice,
    })


if __name__ == '__main__':
    app.run(debug=True)
