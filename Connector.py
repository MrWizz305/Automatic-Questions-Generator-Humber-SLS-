from flask import Flask, request, jsonify
import import_ipynb
from Main import get_next_question, check_answer

app = Flask(__name__)


@app.route("/next-question", methods=["POST"])
def next_question():
    data = request.get_json()

    question_number = data.get("question_number", 1)
    correct_count = data.get("correct_count", 0)
    wrong_count = data.get("wrong_count", 0)
    past_three = data.get("past_three", [])

    result = get_next_question(
        question_number=question_number,
        correct_count=correct_count,
        wrong_count=wrong_count,
        past_three=past_three
    )

    return jsonify(result)


@app.route("/check-answer", methods=["POST"])
def check_answer_route():
    data = request.get_json()

    student_answer = data.get("student_answer", "")
    question_data = data.get("question_data", {})

    result = check_answer(student_answer, question_data)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)