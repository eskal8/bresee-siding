#!/usr/bin/env python3
"""
Flask API for Bresee Siding Photo Analyzer
Run with: python api.py
"""
from flask import Flask, request, jsonify
import subprocess
import tempfile
import os
import json

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'photo' not in request.files:
        return jsonify({"error": "No photo uploaded"}), 400
    
    photo = request.files['photo']
    ref_height = request.form.get('ref_height', 36, type=float)
    
    # Save uploaded file
    with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp:
        photo.save(tmp.name)
        tmp_path = tmp.name
    
    try:
        # Run analyzer
        result = subprocess.run(
            ['python', 'analyze.py', tmp_path, '--ref-height', str(ref_height)],
            capture_output=True, text=True, timeout=60
        )
        
        if result.returncode != 0:
            return jsonify({"error": result.stderr}), 500
        
        return jsonify(json.loads(result.stdout))
    
    finally:
        os.unlink(tmp_path)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "service": "siding-analyzer"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

# For production, use:
# pip install gunicorn
# gunicorn -w 2 -b 0.0.0.0:5000 api:app