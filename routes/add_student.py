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

        conn = sqlite3.connect('students.db')
        cursor = conn.cursor()

        cursor.execute('''
           CREATE TABLE IF NOT EXISTS results (
             id INTEGER PRIMARY KEY AUTOINCREMENT,
             name TEXT,
             reg_no TEXT,
             subject TEXT,
             score INTEGER
            )
        ''')

        cursor.execute('''
            INSERT INTO results(name, reg_no, subject, score)
            VALUES (?, ?, ?, ?)
        ''', (name, reg_no, subject, score))

        conn.commit()
        conn.close()

        return jsonify({'message': 'Student result added successfully'}), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500