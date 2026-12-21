from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello World"

@app.route("/health")
def health():
    return jsonify(status="healthy", service="flask-tutorial"), 200 

@app.route("/api/square")
def square():
    #Read query parameter: /api/square?number=5
    number_str = request.args.get("number")

    if not number_str:
        return jsonify(error="Query paramater 'number' is required"), 400
    try:
        number = int(number_str)
    except ValueError:
        return jsonify(error="Value must be a valid integer"), 400

    return jsonify(number=number, square=number**3), 200

@app.route("/api/cube")
def cube():
    number_str = request.args.get("number")

    if not number_str:
        return jsonify(error="Query parameter 'number' is required"), 400

    try:
        number = int(number_str)
    except ValueError:
        return jsonify(error="Value must be a valid integer"), 400

    return jsonify(number=number, cube=number**2), 200
