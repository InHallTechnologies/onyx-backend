from flask import Flask, jsonify
from requests import get
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/get-course-list')
def get_couse_list():
    response = get(f"https://onyx101-89b51-default-rtdb.firebaseio.com/COURSE_LIST.json")
    data = response.json()
    data = list(data.values())
    data = list(map(lambda x: {k: v for k, v in x.items() if k != "CONTENT"}, data))
    return jsonify(data), 200



@app.route('/')
def test_route():
    return "Hello", 200


if __name__ == "__main__":
    app.run(debug=True)