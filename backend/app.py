from flask import Flask, jsonify, request
from flask_cors import CORS

from db import (
    get_all_students,
    get_student_by_id,
    insert_student,
    update_student as db_update_student,
    delete_student as db_delete_student,
)

app = Flask(__name__)
CORS(app)


@app.route("/students")
def get_students():
    students = get_all_students()
    return jsonify(students), 200


@app.route("/students", methods=["POST"])
def create_student():
    student_data = request.json or {}

    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark", 0)

    if not name or not course:
        return jsonify({"error": "invalid student data"}), 404

    student = insert_student(name, course, mark)
    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    student_data = request.json or {}

    student = db_update_student(
        student_id,
        name=student_data.get("name"),
        course=student_data.get("course"),
        mark=student_data.get("mark"),
    )

    if student is None:
        return jsonify({"error": "student not found"}), 404

    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    student = db_delete_student(student_id)

    if student is None:
        return jsonify({"error": "student not found"}), 404

    return jsonify(student), 200


@app.route("/stats")
def get_stats():
    students = get_all_students()

    if len(students) == 0:
        return jsonify({
            "count": 0,
            "average": 0,
            "min": 0,
            "max": 0
        }), 200

    marks = [student["mark"] for student in students]

    return jsonify({
        "count": len(marks),
        "average": sum(marks) / len(marks),
        "min": min(marks),
        "max": max(marks)
    }), 200


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
