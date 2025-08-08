from flask import Blueprint, request, jsonify
import sqlite3

add_student_bp = Blueprint('add_student', __name__)

@add_student_bp.route('/add_student', methods=['POST'])
def add_student():
    try:
        data = request.get_json

        name = data.get('name')
        reg_no = data.get('reg_no')
        subject = data.get('subject')
        score = data.get('score')

        if not all([name, reg_no, subject, score]):
            return jsonify({'error': 'All fields are required'}), 400


        student = Student(
            name=name,
            reg_no=reg_no,
            subject=subject,
            score=score
        )
        db.session.add(student)
        db.session.comit()

        return jsonify({'message': 'Student result added successfully'}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500