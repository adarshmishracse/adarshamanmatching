from flask import Flask, request, jsonify, render_template
import pandas as pd
from fuzzywuzzy import process
import os

app = Flask(__name__)

data = pd.read_csv('mp_police_data.csv')
names = data['Name'].tolist()


def fuzzy_name_match(query_name, name_list, threshold=80):
    matched_name, score = process.extractOne(query_name, name_list)
    if score >= threshold:
        return matched_name, score
    return None, None


@app.route('/')
def index():
    print("Current Directory:",os.getcwd())
    print("Template Directory Contents:",os.listdir('templates'))
    return render_template('index.html')

@app.route('/match')
def match_name():
    query_name = request.args.get('name')
    matched_name, score = fuzzy_name_match(query_name, names)
    if matched_name:
        return jsonify({'name': matched_name, 'score': score})
    else:
            return jsonify({'error': 'No match found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
