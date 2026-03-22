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
    """
    TODO: Implement this function.
    Loop through GRADE_SCALE. If score >= min_score, return (letter, gpa, True).
    If no bracket matches, the score is below 65 → return ('F', 0.0, False).

    Parameters:
        score (float): A numeric score between 0 and 100

    Returns:
        tuple: (letter_grade: str, gpa: float, passed: bool)
    """
    pass  # TODO: Replace with implementation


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

    # TODO Step 1: Validate student_name
    # - Get 'student_name' from data; strip whitespace
    # - Return 400 with {'error': 'student_name is required'} if missing or empty
    student_name = None  # TODO

    # TODO Step 2: Validate subjects list
    # - Get 'subjects' from data
    # - Return 400 with {'error': '...'} if missing, not a list, empty, or has > 20 items
    subjects = None  # TODO

    # TODO Step 3: Process each subject
    # For each item in subjects:
    #   a. Validate item['name'] (must be non-empty string)
    #   b. Validate item['score'] (must be a number 0–100)
    #      → Collect errors: return 400 with {'errors': [...]} if any
    #   c. Call score_to_grade(score) to get (letter, gpa, passed)
    #   d. Append to subject_results:
    #      { 'name': ..., 'score': ..., 'grade': letter, 'gpa': gpa, 'passed': passed }
    errors = []
    subject_results = []
    # TODO: loop here

    if errors:
        return jsonify({'errors': errors}), 400

    # TODO Step 4: Compute average
    # average = sum of all scores / number of subjects → round to 2 decimal places
    average = None  # TODO

    # TODO Step 5: Look up overall letter grade and GPA
    #   overall_letter, overall_gpa, _ = score_to_grade(average)
    overall_letter = None  # TODO
    overall_gpa = None     # TODO

    # TODO Step 6: Determine status
    # status = 'Pass' if average >= 65 else 'Fail'
    status = None  # TODO

    # TODO Step 7: Collect failed_subjects
    # List of subject names where passed is False
    failed_subjects = []  # TODO

    # TODO Step 8: Find highest and lowest subjects
    # highest = max(subject_results, key=lambda s: s['score'])
    # lowest  = min(subject_results, key=lambda s: s['score'])
    highest = None  # TODO
    lowest  = None  # TODO

    # TODO Step 9: Return the full result object
    # {
    #   'student_name': ...,
    #   'average': ...,
    #   'letter_grade': ...,
    #   'gpa': ...,
    #   'status': ...,
    #   'failed_subjects': [...],
    #   'subject_results': [...],
    #   'highest_subject': { 'name': ..., 'score': ... },
    #   'lowest_subject':  { 'name': ..., 'score': ... },
    # }
    return jsonify({'error': 'Not implemented yet'}), 501  # TODO: replace


if __name__ == '__main__':
    app.run(debug=True)
