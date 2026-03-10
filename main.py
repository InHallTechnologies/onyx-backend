from flask import Flask

app = Flask()

@app.route('/')
def test_route():
    return "Hello World"
g

if __name__ == "__main__":
    app.run(debug=True)