import os
from flask import Flask, render_template, send_from_directory

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/visualizer')
def visualizer():
    # served as a plain static file (not a Jinja template)
    return send_from_directory(os.path.join(app.static_folder, 'visualizer'), 'index.html')


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
