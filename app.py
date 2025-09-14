from flask import Flask, render_template, request, jsonify
import os
from werkzeug.utils import secure_filename
from utils.ocr import extract_text
from utils.ner import extract_entities
from utils.score import get_rule_based_score, ml_predict
from utils.extract_fields import extract_fields

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['file']
    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(file.filename))
        file.save(filepath)

        text = extract_text(filepath)
        entities = extract_entities(text)
        fields = extract_fields(text)
        score = get_rule_based_score(entities, text, fields)
        decision = ml_predict(entities, text, fields)

        if decision == 0 and score <= 1:
            decision_text = "Auto-Approve"
            reason = "Sufficient data found, low complexity"
        else:
            decision_text = "Human Review"
            reason = f"Complexity score={score}, missing fields or key terms present"

        return jsonify({
            "decision": decision_text,
            "reason": reason,
            "entities": entities,
            "fields": fields
        })
    return jsonify({"error": "No file received"}), 400

if __name__ == '__main__':
    app.run(debug=True)
