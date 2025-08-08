import pandas as pd
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from routes.add_student import add_student_bp
from models import db, Student

app = Flask(__name__)

# Google Sheet Config
SHEET_ID = "1w45Gt1N17QlnE4FURnUhrriV5bx2PKau7Y601dotbTw"
SHEET_NAME = "Sheet1"
URL =  f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet={SHEET_NAME}"

# Database Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Blueprint Route Registration
app.register_blueprint(add_student_bp)

# Create tables
with app.app_context():
    db.create_all()

@app.route('/result', methods=['GET'])
def get_result():
    name = request.args.get('name', '').strip().lower()
    if not name:
        return jsonify({'error': 'Please provide a valid student name as ?name='}), 400

    try:
        df = pd.read_csv(URL)
        df.columns = df.columns.str.strip().str.lower()

        if 'name' not in df.columns:
            return jsonify({'error': 'Google Sheet missing "name" column'}), 500

        df['name'] = df['name'].astype(str).str.strip().str.lower()
        result = df[df['name'] == name].to_dict(orient='records')

        db_results = Student.query.filter(
            Student.name.ilike(name)
        ).all()
        db_results_dict = [
            {
                "name":student.name,
                "reg_no": student.reg_no,
                "subject": student.subject,
                "score": student.score
            }
            for student in db_results
        ]

        combined_results = result + db_results_dict

        if not combined_results:
            return jsonify({'message': 'Student not found'}), 404

        return jsonify(combined_results)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
