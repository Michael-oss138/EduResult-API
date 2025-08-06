import pandas as pd
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from routes.add_student import add_student_bp

app = Flask(__name__)

# Google Sheet Config
SHEET_ID = "1w45Gt1N17QlnE4FURnUhrriV5bx2PKau7Y601dotbTw"
SHEET_NAME = "Sheet1"
URL =  f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet={SHEET_NAME}"

# Database Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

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
        df['name'] = df['name'].astype(str).str.strip().str.lower()
        result = df[df['name'] == name]

        if result.empty:
            return jsonify({'message': 'Student not found'}), 404

        return jsonify(result.to_dict(orient='records'))

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
