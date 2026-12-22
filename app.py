import json
import os
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, jsonify
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError

load_dotenv()
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16384

@app.get('/api')
def api():
    try:
        data = json.loads((Path(__file__).parent / 'data/items.json').read_text())
        if not isinstance(data, list):
            raise ValueError('Expected a list')
        return jsonify(data)
    except (OSError, ValueError):
        return jsonify(error='API data is unavailable'), 500

@app.route('/', methods=['GET', 'POST'])
def index():
    error = None
    values = {'name': '', 'email': '', 'message': ''}
    status = 200
    if request.method == 'POST':
        values = {key: request.form.get(key, '').strip() for key in values}
        if not all(values.values()):
            error, status = 'All fields are required.', 400
        elif any(len(v) > limit for v, limit in zip(values.values(), [100, 254, 2000])):
            error, status = 'One or more fields exceed the allowed length.', 400
        elif '@' not in values['email'] or '.' not in values['email'].rsplit('@', 1)[-1]:
            error, status = 'Enter a valid email address.', 400
        elif not os.getenv('MONGODB_URI'):
            error, status = 'Database is not configured. Set MONGODB_URI.', 503
        else:
            try:
                with MongoClient(os.environ['MONGODB_URI'], serverSelectionTimeoutMS=5000, connectTimeoutMS=5000) as client:
                    client[os.getenv('MONGODB_DATABASE', 'flask_assignment')].submissions.insert_one(values.copy())
                return redirect(url_for('success'), code=303)
            except (PyMongoError, ValueError):
                error, status = 'Unable to save data. Check the database connection and try again.', 503
    return render_template('index.html', error=error, values=values), status

@app.get('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
