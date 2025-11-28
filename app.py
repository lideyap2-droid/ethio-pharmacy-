from flask import Flask, render_template, send_from_directory
from flask_sqlalchemy import SQLAlchemy
import os
app = Flask(__name__)
app.config['SECRET_KEY'] = 'ethio_dev_secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ethio_pwa.db'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
db = SQLAlchemy(app)

@app.route('/static/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/favicon.ico')
def favicon():
    return send_from_directory('static', 'icons/favicon-32.png')

@app.route('/service-worker.js')
def sw():
    return send_from_directory('static', 'sw.js')

@app.route('/manifest.json')
def manifest():
    return send_from_directory('static', 'manifest.json')

@app.route('/')
def index():
    return render_template('index.html', brand='ethio pharmacy')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
