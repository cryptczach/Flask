from flask import Flask, request, jsonify, render_template

app = Flask(__name__)


# ─────────────────────────────────────────────
# Grade Scale
# ─────────────────────────────────────────────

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
    """Return (letter_grade, gpa, passed) for a given numeric score."""
    for min_score, letter, gpa in GRADE_SCALE:
        if score >= min_score:
            return letter, gpa, True
    return 'F', 0.0, False


# ─────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('grades.html')


@app.route('/api/grades', methods=['POST'])
def compute_grades():
    data = request.get_json()

    if not data:
        return jsonify({'error': 'No data provided'}), 400

    # Step 1: Validate student_name
    student_name = data.get('student_name', '').strip()
    if not student_name:
        return jsonify({'error': 'student_name is required'}), 400

    # Step 2: Validate subjects list
    subjects = data.get('subjects')
    if not subjects or not isinstance(subjects, list):
        return jsonify({'error': 'subjects must be a non-empty list'}), 400
    if len(subjects) > 20:
        return jsonify({'error': 'A maximum of 20 subjects is allowed'}), 400

    # Step 3: Process each subject
    errors = []
    subject_results = []
    for idx, item in enumerate(subjects):
        name = str(item.get('name', '')).strip() if isinstance(item, dict) else ''
        score_raw = item.get('score') if isinstance(item, dict) else None

        if not name:
            errors.append(f'Subject {idx + 1}: name is required')
            continue

        if score_raw is None or not isinstance(score_raw, (int, float)):
            errors.append(f'Subject "{name}": score must be a number')
            continue

        score = float(score_raw)
        if not (0 <= score <= 100):
            errors.append(f'Subject "{name}": score must be between 0 and 100')
            continue

        letter, gpa, passed = score_to_grade(score)
        subject_results.append({
            'name':   name,
            'score':  score,
            'grade':  letter,
            'gpa':    gpa,
            'passed': passed,
        })

    if errors:
        return jsonify({'errors': errors}), 400

    if not subject_results:
        return jsonify({'error': 'No valid subjects provided'}), 400

    # Step 4: Compute overall average
    scores  = [s['score'] for s in subject_results]
    average = round(sum(scores) / len(scores), 2)

    # Step 5: Overall letter grade
    overall_letter, overall_gpa, _ = score_to_grade(average)

    # Step 6: Status
    status = 'Pass' if average >= 65 else 'Fail'

    # Step 7: Failed subjects
    failed_subjects = [s['name'] for s in subject_results if not s['passed']]

    # Step 8: Highest and lowest
    highest = max(subject_results, key=lambda s: s['score'])
    lowest  = min(subject_results, key=lambda s: s['score'])

    return jsonify({
        'student_name':    student_name,
        'average':         average,
        'letter_grade':    overall_letter,
        'gpa':             overall_gpa,
        'status':          status,
        'failed_subjects': failed_subjects,
        'subject_results': subject_results,
        'highest_subject': {'name': highest['name'], 'score': highest['score']},
        'lowest_subject':  {'name': lowest['name'],  'score': lowest['score']},
    })


if __name__ == '__main__':
    app.run(debug=True)
