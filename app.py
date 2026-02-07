from flask import Flask, render_template, jsonify, send_from_directory
import webbrowser
from threading import Timer
import os

app = Flask(__name__, template_folder='templates')

# 5 Levels ka data
LEVELS_DATA = {
    1: {13: 1, 31: 5, 99: 1}, 
    2: {13: 1, 28: 17, 31: 5, 45: 22, 99: 1}, 
    3: {13: 1, 28: 17, 31: 5, 45: 22, 69: 33, 82: 42, 99: 1}, 
    4: {13: 1, 28: 17, 31: 5, 45: 22, 69: 33, 82: 42, 88: 71, 94: 51, 99: 1}, 
    5: {13: 1, 20: 2, 28: 17, 31: 5, 45: 22, 55: 10, 69: 33, 82: 42, 88: 71, 94: 51, 98: 2, 99: 1}
}

def open_browser():
    """Ye function browser ko auto-open karega"""
    webbrowser.open_new("http://127.0.0.1:5000")

@app.route('/')
def index():
    return render_template('myproject.html')

@app.route('/get_level_data/<int:lvl>')
def get_level_data(lvl):
    snakes = LEVELS_DATA.get(lvl, LEVELS_DATA[1])
    return jsonify({"snakes": snakes, "level": lvl})

@app.route('/style.css')
def styles():
    return send_from_directory('templates', 'style.css')

if __name__ == '__main__':
    # Server start hone ke 2 second baad browser khulega
    Timer(2, open_browser).start()
    
    print("---------------------------------------------")
    print("Game start ho rahi hai... Browser check karein!")
    print("---------------------------------------------")
    
    app.run(debug=False)