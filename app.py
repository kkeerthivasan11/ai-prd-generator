import os
from flask import Flask, render_template, request, jsonify, send_file
from dotenv import load_dotenv
from utils.gemini_client import generate_prd
from utils.pdf_generator import export_to_pdf
import uuid

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "prd-gen-secret-123")

# Ensure exports directory exists
os.makedirs('exports', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.json
        notes = data.get('notes')
        
        if not notes:
            return jsonify({"error": "No notes provided"}), 400
            
        prd_content = generate_prd(notes)
        return jsonify({"prd": prd_content})
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route('/export', methods=['POST'])
def export():
    try:
        data = request.json
        prd_content = data.get('prd')
        
        if not prd_content:
            return jsonify({"error": "No PRD content provided"}), 400
            
        filename = f"PRD_{uuid.uuid4().hex[:8]}.pdf"
        filepath = export_to_pdf(prd_content, filename)
        
        return send_file(filepath, as_attachment=True, download_name=filename)
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
